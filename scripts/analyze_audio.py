#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.24,<3"]
# ///
"""Measure a song's beat timestamps and create local validation artifacts."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import struct
import subprocess
import sys
import wave
import zlib
from pathlib import Path

import numpy as np


def validate_beats(data: dict, duration: float) -> None:
    """Enforce the lecturer's schema and additional timing invariants."""
    if isinstance(duration, bool) or not isinstance(duration, (int, float)) or not math.isfinite(duration) or duration <= 0:
        raise ValueError("Audio duration must be positive and finite")
    if not isinstance(data, dict) or set(data) != {"bpm", "beats"}:
        raise ValueError("Expected exactly bpm and beats fields")
    bpm = data["bpm"]
    if isinstance(bpm, bool) or not isinstance(bpm, (int, float)) or not math.isfinite(bpm) or not 60 <= bpm <= 200:
        raise ValueError("BPM must be a finite number between 60 and 200")
    beats = data["beats"]
    if not isinstance(beats, list) or not beats:
        raise ValueError("beats must be a nonempty array")
    previous = -1.0
    for beat in beats:
        if isinstance(beat, bool) or not isinstance(beat, (int, float)) or not math.isfinite(beat):
            raise ValueError("Every beat must be a finite number")
        if not 0 <= beat < duration:
            raise ValueError("Beat lies outside the playable audio duration")
        if beat <= previous:
            raise ValueError("Beat timestamps must be strictly increasing")
        previous = beat


def load_audio(path: Path) -> tuple[np.ndarray, int, str]:
    if not path.is_file():
        raise ValueError(f"Audio input not found: {path}")
    if path.suffix.lower() == ".wav":
        try:
            with wave.open(str(path), "rb") as source:
                rate, channels, width = source.getframerate(), source.getnchannels(), source.getsampwidth()
                frames = source.getnframes()
                raw = source.readframes(frames)
            if len(raw) != frames * channels * width:
                raise ValueError("Truncated PCM WAV data")
            if width == 1:
                samples = (np.frombuffer(raw, dtype=np.uint8).astype(np.float32) - 128) / 128
            elif width == 2:
                samples = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768
            elif width == 3:
                values = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 3).astype(np.int32)
                signed = values[:, 0] | (values[:, 1] << 8) | (values[:, 2] << 16)
                samples = ((signed ^ 0x800000) - 0x800000).astype(np.float32) / 8388608
            elif width == 4:
                samples = np.frombuffer(raw, dtype="<i4").astype(np.float32) / 2147483648
            else:
                raise ValueError("Unsupported PCM sample width")
            samples = samples.reshape(-1, channels).mean(axis=1)
            return samples, rate, "PCM WAV"
        except (wave.Error, EOFError):
            pass  # FFmpeg handles compressed, floating-point, and unusual WAV variants.
    try:
        result = subprocess.run(
            ["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-map", "0:a:0", "-vn",
             "-ac", "1", "-ar", "44100", "-f", "f32le", "pipe:1"],
            capture_output=True, check=False,
        )
    except FileNotFoundError as error:
        raise ValueError("FFmpeg is required to decode this audio format") from error
    if result.returncode or not result.stdout:
        raise ValueError("FFmpeg could not decode a nonempty audio track")
    return np.frombuffer(result.stdout, dtype="<f4").copy(), 44100, "FFmpeg mono PCM"


def spectral_onsets(samples: np.ndarray, rate: int) -> tuple[np.ndarray, np.ndarray]:
    """Centered multiband log spectral flux, sampled at approximately 5 ms."""
    window_size = 2 ** round(math.log2(rate * 0.046))
    hop = max(1, round(rate * 0.005))
    padded = np.pad(samples, (window_size // 2, window_size // 2))
    frames = np.lib.stride_tricks.sliding_window_view(padded, window_size)[::hop]
    window = np.hanning(window_size)
    frequencies = np.fft.rfftfreq(window_size, 1 / rate)
    bands = [(30, 200), (200, 1000), (1000, 4000), (4000, 12000)]
    masks = [(frequencies >= low) & (frequencies < high) for low, high in bands]
    features = []
    previous = None
    for start in range(0, len(frames), 512):
        magnitude = np.log1p(10 * np.abs(np.fft.rfft(frames[start:start + 512] * window, axis=1)))
        first = magnitude[:1] if previous is None else previous
        flux = np.maximum(np.diff(magnitude, axis=0, prepend=first), 0)
        features.append(np.column_stack([flux[:, mask].mean(axis=1) for mask in masks if mask.any()]))
        previous = magnitude[-1:]
    bands_flux = np.concatenate(features, axis=0)
    normalized = bands_flux / np.maximum(np.quantile(bands_flux, 0.95, axis=0), 1e-9)
    novelty = normalized.mean(axis=1)
    novelty = np.maximum(novelty - np.median(novelty), 0)
    return np.arange(len(novelty)) * hop / rate, novelty


def tempo_candidates(times: np.ndarray, novelty: np.ndarray, bpm_hint: float | None) -> tuple[float, list[dict]]:
    step = times[1] - times[0]
    centered = novelty - novelty.mean()
    length = 2 ** math.ceil(math.log2(2 * len(centered)))
    spectrum = np.fft.rfft(centered, n=length)
    correlation = np.fft.irfft(np.abs(spectrum) ** 2, n=length)[:len(centered)]
    if correlation[0] <= 1e-12:
        raise ValueError("No rhythmic onset activity was detected")
    low = max(1, int(math.floor(60 / (200 * step))))
    high = min(len(correlation) - 2, int(math.ceil(60 / (60 * step))))
    peaks = [lag for lag in range(low, high + 1)
             if correlation[lag] >= correlation[lag - 1] and correlation[lag] >= correlation[lag + 1]]
    candidates = []
    for lag in peaks:
        left, center, right = correlation[lag - 1:lag + 2]
        denominator = left - 2 * center + right
        fraction = 0.5 * (left - right) / denominator if denominator < 0 else 0.0
        period = (lag + float(np.clip(fraction, -0.5, 0.5))) * step
        bpm = 60 / period
        if 59.5 <= bpm <= 200.5 and center > 0:
            candidates.append((float(center / correlation[0]), period))
    if not candidates:
        raise ValueError("No supported tempo in the lecturer's 60–200 BPM range")
    candidates.sort(reverse=True)
    if candidates[0][0] < 0.10:
        raise ValueError("Rhythmic periodicity is too weak for reliable automatic analysis")
    viable = [candidate for candidate in candidates if candidate[0] >= 0.45 * candidates[0][0]]
    chosen = viable[0] if bpm_hint is None else min(viable, key=lambda x: abs(math.log2(60 / x[1] / bpm_hint)))
    return chosen[1], [{"bpm": round(60 / p, 4), "correlation": round(score, 4)} for score, p in candidates[:5]]


def time_domain_onsets(samples: np.ndarray, rate: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Short-block energy rises independently corroborate spectral detections."""
    hop = max(1, round(rate * 0.002))
    padded = np.pad(samples, (0, -len(samples) % hop))
    blocks = padded.reshape(-1, hop)
    rms = np.sqrt(np.mean(blocks.astype(np.float64) ** 2, axis=1))
    noise_floor = max(float(np.quantile(rms, 0.10)) * 0.1, 1e-6)
    log_rms = np.log(rms + noise_floor)
    rises = np.maximum(np.diff(log_rms, prepend=math.log(noise_floor)), 0)
    # A sizable absolute change matters more than a large ratio in near silence.
    strength = rises * np.sqrt(rms)
    return np.arange(len(rms)) * hop / rate, rms, strength


def fit_grid(times: np.ndarray, novelty: np.ndarray, period: float, duration: float) -> tuple[float, float]:
    """Fit phase and period from actual peaks; calculate all positions absolutely."""
    step = times[1] - times[0]
    peak_indices = np.flatnonzero((novelty[1:-1] > novelty[:-2]) & (novelty[1:-1] >= novelty[2:])) + 1
    if len(peak_indices) < 3:
        raise ValueError("Too few audio onset peaks")
    peak_times = times[peak_indices]
    weights = novelty[peak_indices]
    phase_options = np.arange(0, period, step)
    phase_scores = []
    for phase in phase_options:
        distance = np.abs((peak_times - phase + period / 2) % period - period / 2)
        phase_scores.append(float(np.sum(weights * np.exp(-0.5 * (distance / 0.035) ** 2))))
    phase = float(phase_options[np.argmax(phase_scores)])
    for _ in range(2):
        positions = np.arange(math.floor(-phase / period), math.ceil((duration - phase) / period) + 1)
        matched, indices = [], []
        for index in positions:
            distance = np.abs(peak_times - (phase + index * period))
            candidates = np.flatnonzero(distance <= min(0.10, period * 0.20))
            if len(candidates):
                best = candidates[np.argmax(weights[candidates])]
                matched.append(peak_times[best])
                indices.append(index)
        if len(indices) < 3:
            raise ValueError("Insufficient beat-grid support")
        slope, intercept = np.polyfit(indices, matched, 1)
        if abs(slope - period) / period > 0.08:
            break
        period, phase = float(slope), float(intercept)
    return phase, period


def audit_attacks(samples: np.ndarray, rate: int, entries: list[dict], fps: int) -> dict:
    """Compare beat positions against a separate short-window sample-energy attack check."""
    cumulative = np.concatenate(([0.0], np.cumsum(samples.astype(np.float64) ** 2)))
    window = max(1, round(rate * 0.003))
    radius = round(rate * 0.015)
    stride = max(1, round(rate * 0.00025))
    differences, frame_errors = [], []
    for entry in entries:
        if entry["status"] != "audio_onset":
            continue
        beat = entry["time"]
        position = round(beat * rate)
        positions = np.arange(max(window, position - radius), min(len(samples) - window, position + radius) + 1, stride)
        if not len(positions):
            continue
        before = np.sqrt((cumulative[positions] - cumulative[positions - window]) / window)
        after = np.sqrt((cumulative[positions + window] - cumulative[positions]) / window)
        attack = float(positions[np.argmax(after - before)] / rate)
        frame_time = math.floor(beat * fps + 0.5) / fps
        entry["local_attack_seconds"] = round(attack, 6)
        differences.append(abs(beat - attack))
        frame_errors.append(abs(frame_time - attack))
    return {"checked_audio_attacks": len(differences),
            "max_beat_to_attack_ms": round(1000 * max(differences), 4) if differences else None,
            "mean_beat_to_attack_ms": round(1000 * float(np.mean(differences)), 4) if differences else None,
            "max_frame_to_attack_ms": round(1000 * max(frame_errors), 4) if frame_errors else None}


def analyze(samples: np.ndarray, rate: int, fps: int = 30, bpm_hint: float | None = None,
            candidate_review: bool = False) -> tuple[dict, dict]:
    if isinstance(rate, bool) or not isinstance(rate, int) or rate < 8000 or isinstance(fps, bool) or not isinstance(fps, int) or fps <= 0:
        raise ValueError("Sample rate must be at least 8000 Hz and FPS positive")
    if samples.ndim != 1 or not len(samples) or not np.isfinite(samples).all():
        raise ValueError("Expected nonempty, finite mono audio samples")
    duration = len(samples) / rate
    if duration < 3 or np.max(np.abs(samples)) < 1e-5:
        raise ValueError("Audio is too short or silent for beat analysis")
    if bpm_hint is not None and (not math.isfinite(bpm_hint) or not 60 <= bpm_hint <= 200):
        raise ValueError("BPM hint must be between 60 and 200")
    times, novelty = spectral_onsets(samples, rate)
    period, candidates = tempo_candidates(times, novelty, bpm_hint)
    phase, period = fit_grid(times, novelty, period, duration)
    energy_times, rms, strength = time_domain_onsets(samples, rate)
    grid_indices = np.arange(math.floor(-phase / period), math.ceil((duration - phase) / period) + 1)
    entries = []
    global_threshold = max(float(np.quantile(novelty, 0.90)) * 0.35, 1e-6)
    for index in grid_indices:
        predicted = float(phase + index * period)
        # A centered spectral window may peak slightly before a beat at t=0.
        if predicted < -0.045 or predicted >= duration:
            continue
        window = np.flatnonzero(np.abs(times - predicted) <= min(0.10, 0.20 * period))
        peak = int(window[np.argmax(novelty[window])]) if len(window) else 0
        spectral_time = float(times[peak])
        energy_window = np.flatnonzero((energy_times >= spectral_time - 0.025) & (energy_times <= spectral_time + 0.045))
        energy_peak = int(energy_window[np.argmax(strength[energy_window])]) if len(energy_window) else 0
        baseline = np.median(strength[max(0, energy_peak - 20):energy_peak + 21])
        supported = novelty[peak] >= global_threshold and strength[energy_peak] > max(0.002, 2 * baseline)
        boundary = predicted <= 0.035 and rms[0] >= max(0.01, float(np.quantile(rms, 0.90)) * 0.25)
        if boundary:
            # An active signal at the exact beginning supports the first grid boundary.
            beat, status = 0.0, "opening_boundary"
        elif supported:
            beat, status = float(energy_times[energy_peak]), "audio_onset"
        elif novelty[peak] >= global_threshold:
            beat, status = max(0.0, spectral_time), "spectral_only"
        else:
            beat, status = max(0.0, predicted), "unconfirmed_grid"
        if beat >= duration:
            continue
        entries.append({"index": int(index), "time": round(beat, 6), "status": status,
                        "grid_seconds": round(predicted, 6), "spectral_peak_seconds": round(spectral_time, 6),
                        "energy_peak_seconds": round(float(energy_times[energy_peak]), 6),
                        "novelty": round(float(novelty[peak]), 5), "energy_rise": round(float(strength[energy_peak]), 5)})
    # Only interpolate a missing position bracketed by directly supported beats.
    # Opening and trailing gaps are never extrapolated without audio evidence.
    grid_count = len(entries)
    confirmed = [i for i, entry in enumerate(entries) if entry["status"] != "unconfirmed_grid"]
    minimum_coverage = 0.40 if candidate_review else 0.65
    if len(confirmed) < 3 or len(confirmed) < minimum_coverage * len(entries):
        raise ValueError("Too few grid positions supported by audio; review tempo or supply a BPM hint")
    excluded = entries[:confirmed[0]] + entries[confirmed[-1] + 1:]
    entries = entries[confirmed[0]:confirmed[-1] + 1]
    unsupported = [entry for entry in entries if entry["status"] == "unconfirmed_grid"]
    if candidate_review:
        # Candidate comparison must expose sparse evidence instead of inventing a
        # continuous beat grid. A review output is not a production timing approval.
        entries = [entry for entry in entries if entry["status"] != "unconfirmed_grid"]
    else:
        if any(a["status"] == b["status"] == "unconfirmed_grid" for a, b in zip(entries, entries[1:])):
            raise ValueError("Consecutive unsupported beats require manual review")
        for i, entry in enumerate(entries):
            if entry["status"] == "unconfirmed_grid":
                entry["time"] = round((entries[i - 1]["time"] + entries[i + 1]["time"]) / 2, 6)
                entry["status"] = "interpolated_review"
    direct = [entry for entry in entries if entry["status"] in {"audio_onset", "opening_boundary"}]
    measured = direct if len(direct) >= 3 else [entry for entry in entries if entry["status"] != "interpolated_review"]
    slope, intercept = np.polyfit([e["index"] for e in measured], [e["time"] for e in measured], 1)
    # A centered flux peak can predict a nonexistent beat just before the exact
    # end. Re-evaluate discarded candidates in the fitted attack-time domain.
    terminal = [entry for entry in excluded if intercept + entry["index"] * slope >= duration - 0.002]
    excluded_boundaries = len(excluded) - len(terminal)
    bpm = round(60 / float(slope), 4)
    beats = {"bpm": bpm, "beats": [e["time"] for e in entries]}
    validate_beats(beats, duration)
    errors = [abs(math.floor(e["time"] * fps + 0.5) / fps - e["time"]) for e in entries]
    residuals = [abs(e["time"] - (float(intercept) + e["index"] * float(slope))) for e in measured]
    counts = {status: sum(e["status"] == status for e in entries)
              for status in ("audio_onset", "opening_boundary", "spectral_only", "interpolated_review")}
    intervals = np.diff([e["time"] for e in entries])
    index_steps = np.diff([e["index"] for e in entries])
    per_beat_intervals = intervals / index_steps
    attack_audit = audit_attacks(samples, rate, entries, fps)
    max_attack_error = attack_audit["max_frame_to_attack_ms"]
    diagnostics = {"duration_seconds": duration, "sample_rate": rate, "samples": len(samples),
                   "bpm": bpm, "bpm_hint": bpm_hint, "tempo_candidates": candidates,
                   "beat_count": len(entries), "first_beat": beats["beats"][0], "last_beat": beats["beats"][-1],
                   "beat_status_counts": counts, "opening_beats_first_5s": sum(t < 5 for t in beats["beats"]),
                   "fps": fps, "max_frame_quantization_error_ms": round(1000 * max(errors), 4),
                   "max_measured_grid_residual_ms": round(1000 * max(residuals), 4),
                   "mean_measured_grid_residual_ms": round(1000 * float(np.mean(residuals)), 4),
                   "excluded_unsupported_boundary_positions": excluded_boundaries,
                   "excluded_terminal_boundary_positions": len(terminal),
                   "candidate_review_mode": candidate_review,
                   "candidate_grid_positions": grid_count,
                   "unsupported_interior_positions": len(unsupported),
                   "unsupported_interior_grid_seconds": [e["grid_seconds"] for e in unsupported],
                   "unsupported_boundary_grid_seconds": [e["grid_seconds"] for e in excluded if e not in terminal],
                   "supported_grid_fraction": round(len(confirmed) / max(1, grid_count - len(terminal)), 6),
                   "interval_statistics": {"mean_seconds": round(float(np.mean(per_beat_intervals)), 6),
                                           "standard_deviation_ms": round(float(np.std(per_beat_intervals) * 1000), 4),
                                           "min_seconds": round(float(np.min(per_beat_intervals)), 6),
                                           "max_seconds": round(float(np.max(per_beat_intervals)), 6),
                                           "max_raw_gap_seconds": round(float(np.max(intervals)), 6),
                                           "normalization": "interval divided by ordinal index difference"},
                   "attack_audit": attack_audit,
                   "review_required": bool(counts["spectral_only"] or counts["interpolated_review"] or excluded_boundaries or unsupported
                                           or max(residuals) > 1 / fps or max_attack_error is None
                                           or max_attack_error > 1000 / fps),
                   "beat_details": entries}
    return beats, diagnostics


def click_mix(samples: np.ndarray, rate: int, beats: dict) -> np.ndarray:
    validate_beats(beats, len(samples) / rate)
    gain = 0.72 / max(1.0, float(np.max(np.abs(samples))))
    output = samples.astype(np.float64) * gain
    length = max(1, round(rate * 0.035))
    t = np.arange(length) / rate
    click = 0.25 * np.cos(2 * np.pi * 1500 * t) * np.exp(-t * 125)
    for beat in beats["beats"]:
        start = min(len(output) - 1, math.floor(beat * rate + 0.5))
        count = min(length, len(output) - start)
        output[start:start + count] += click[:count]
    return np.clip(output, -1, 1)


def write_click(path: Path, samples: np.ndarray, rate: int, beats: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    mixed = click_mix(samples, rate, beats)
    with wave.open(str(path), "wb") as output:
        output.setnchannels(1)
        output.setsampwidth(2)
        output.setframerate(rate)
        output.writeframes(np.rint(mixed * 32767).astype("<i2").tobytes())


def verify_click(path: Path, source: np.ndarray, rate: int, beats: dict) -> dict:
    """Read the actual mixed WAV and isolate the added clicks from the song."""
    with wave.open(str(path), "rb") as output:
        if (output.getframerate(), output.getnframes(), output.getnchannels(), output.getsampwidth()) != (rate, len(source), 1, 2):
            raise ValueError("Temporary click track format or duration is incorrect")
        mixed = np.frombuffer(output.readframes(output.getnframes()), dtype="<i2").astype(np.float64) / 32767
    gain = 0.72 / max(1.0, float(np.max(np.abs(source))))
    residual = mixed - source.astype(np.float64) * gain
    active = np.flatnonzero(np.abs(residual) > 0.15)
    starts = active[np.r_[True, np.diff(active) > round(rate * 0.10)]] if len(active) else active
    expected = np.minimum(len(source) - 1, np.floor(np.array(beats["beats"]) * rate + 0.5).astype(int))
    if len(starts) != len(expected) or np.max(np.abs(starts - expected)) > 1:
        raise ValueError("Temporary click-track sample placement verification failed")
    return {"click_count": len(starts), "duration_seconds": len(mixed) / rate,
            "max_click_start_error_samples": int(np.max(np.abs(starts - expected))),
            "human_listening_review": "separate listening review required"}


# Small bitmap glyphs for a dependency-free diagnostic PNG.
GLYPHS = {"0":"111/101/101/101/111", "1":"010/110/010/010/111", "2":"111/001/111/100/111",
          "3":"111/001/111/001/111", "4":"101/101/111/001/001", "5":"111/100/111/001/111",
          "6":"111/100/111/101/111", "7":"111/001/010/010/010", "8":"111/101/111/101/111",
          "9":"111/101/111/001/111", ".":"000/000/000/000/010", "-":"000/000/111/000/000",
          "A":"010/101/111/101/101", "B":"110/101/110/101/110", "C":"111/100/100/100/111",
          "D":"110/101/101/101/110", "E":"111/100/110/100/111", "F":"111/100/110/100/100",
          "G":"111/100/101/101/111", "H":"101/101/111/101/101", "I":"111/010/010/010/111",
          "L":"100/100/100/100/111", "M":"101/111/111/101/101", "N":"101/111/111/111/101",
          "O":"111/101/101/101/111", "P":"110/101/110/100/100", "R":"110/101/110/101/101",
          "S":"111/100/111/001/111", "T":"111/010/010/010/010", "U":"101/101/101/101/111",
          "V":"101/101/101/101/010", "W":"101/101/111/111/101", "Y":"101/101/010/010/010",
          ":":"000/010/000/010/000", " ":"000/000/000/000/000"}


def draw_text(image: np.ndarray, x: int, y: int, text: str, color: tuple, scale: int = 3) -> None:
    for letter in text.upper():
        for row, line in enumerate(GLYPHS.get(letter, GLYPHS[" "]).split("/")):
            for column, value in enumerate(line):
                if value == "1":
                    image[y + row * scale:y + (row + 1) * scale, x + column * scale:x + (column + 1) * scale] = color
        x += 4 * scale


def write_waveform(path: Path, samples: np.ndarray, rate: int, beats: dict, diagnostics: dict) -> None:
    width, height = 1440, 650
    image = np.full((height, width, 3), (248, 250, 252), dtype=np.uint8)
    ink, waveform, marker, uncertain = (26, 42, 61), (32, 105, 145), (207, 67, 45), (180, 125, 20)
    draw_text(image, 44, 24, f"WAVEFORM AND BEATS  {beats['bpm']:.2f} BPM  {len(beats['beats'])} BEATS", ink, 3)
    draw_text(image, 44, 51, "BLUE WAVEFORM  RED AUDIO BEATS  GOLD REVIEW", ink, 2)
    duration = len(samples) / rate
    for top, bottom, stop, label in [(100, 325, duration, "FULL SONG"), (400, 590, min(6, duration), "OPENING")]:
        left, right = 68, width - 48
        center = (top + bottom) // 2
        draw_text(image, left, top - 19, label, ink, 2)
        image[top:bottom, left:right] = (235, 241, 246)
        image[center:center + 1, left:right] = (178, 192, 206)
        tick = 5 if stop > 15 else 1
        for second in range(0, math.floor(stop) + 1, tick):
            x = left + round(second / stop * (right - left - 1))
            image[top:bottom, x:x + 1] = (205, 215, 224)
            draw_text(image, max(0, x - 5), bottom + 8, f"{second}S", ink, 2)
        edges = np.linspace(0, min(len(samples), round(stop * rate)), right - left + 1).astype(int)
        amplitude = max(1e-6, float(np.max(np.abs(samples))))
        half = (bottom - top - 8) / 2
        for column, (a, b) in enumerate(zip(edges, edges[1:])):
            values = samples[a:max(a + 1, b)]
            if not len(values):
                continue
            high = center - round(float(values.max()) / amplitude * half)
            low = center - round(float(values.min()) / amplitude * half)
            image[high:low + 1, left + column] = waveform
        for entry in diagnostics["beat_details"]:
            time = entry["time"]
            if time >= stop:
                continue
            x = left + round(time / stop * (right - left - 1))
            color = marker if entry["status"] in {"audio_onset", "opening_boundary"} else uncertain
            image[top:bottom, x] = color
            image[top:top + 5, max(left, x - 2):min(right, x + 3)] = color
        if diagnostics.get("candidate_review_mode"):
            missing = diagnostics["unsupported_interior_grid_seconds"] + diagnostics["unsupported_boundary_grid_seconds"]
            for time in missing:
                if not 0 <= time < stop:
                    continue
                x = left + round(time / stop * (right - left - 1))
                for y in range(top, bottom, 10):
                    image[y:min(y + 5, bottom), x] = uncertain
    def chunk(name: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name + data) & 0xffffffff)
    raw = b"".join(b"\x00" + row.tobytes() for row in image)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, level=6)) + chunk(b"IEND", b"")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(png)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio", type=Path, help="Approved audio file (WAV or FFmpeg-supported format)")
    parser.add_argument("--output-dir", type=Path, required=True, help="Directory for beats.json and default artifacts")
    parser.add_argument("--waveform", type=Path, help="Optional alternate beats.png path")
    parser.add_argument("--diagnostics", type=Path, help="Optional alternate diagnostics JSON path")
    parser.add_argument("--click-track", type=Path, help="Optional temporary mixed click-track WAV")
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--bpm-hint", type=float, help="Optional requested tempo to resolve plausible octave ambiguity")
    parser.add_argument("--candidate-review", action="store_true", help="Export supported candidate beats and flag gaps for review, without interpolating unsupported positions")
    args = parser.parse_args(argv)
    try:
        beat_path = args.output_dir / "beats.json"
        waveform_path = args.waveform or args.output_dir / "beats.png"
        diagnostic_path = args.diagnostics or args.output_dir / "beat-analysis.json"
        outputs = [beat_path, waveform_path, diagnostic_path] + ([args.click_track] if args.click_track else [])
        resolved = [path.resolve() for path in outputs]
        if args.audio.resolve() in resolved or len(set(resolved)) != len(resolved):
            raise ValueError("Input and output paths must be distinct")
        project = Path(__file__).resolve().parent.parent
        if args.audio.resolve().is_relative_to(project / "practice") and any(not p.is_relative_to(project / "work") for p in resolved):
            raise ValueError("Practice outputs must remain under the ignored work/ directory")
        samples, rate, decoder = load_audio(args.audio)
        beats, diagnostics = analyze(samples, rate, args.fps, args.bpm_hint, args.candidate_review)
        diagnostics.update({"input_name": args.audio.name, "decoder": decoder,
                            "input_sha256": hashlib.sha256(args.audio.read_bytes()).hexdigest(), "numpy_version": np.__version__})
        for path in outputs:
            path.parent.mkdir(parents=True, exist_ok=True)
        beat_path.write_text(json.dumps(beats, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        write_waveform(waveform_path, samples, rate, beats, diagnostics)
        if args.click_track:
            write_click(args.click_track, samples, rate, beats)
            diagnostics["click_validation"] = verify_click(args.click_track, samples, rate, beats)
        diagnostic_path.write_text(json.dumps(diagnostics, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(f"{diagnostics['duration_seconds']:.3f}s | {beats['bpm']:.4f} BPM | {len(beats['beats'])} beats | "
              f"opening {diagnostics['opening_beats_first_5s']} | review required: {diagnostics['review_required']}")
        return 0
    except (ValueError, OSError, wave.Error) as error:
        print(f"Audio analysis failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
