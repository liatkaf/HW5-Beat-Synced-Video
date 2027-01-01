"""Local acoustic cue analysis for a human lyric review, not a speech recognizer."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_HASH = "91dcc65a90a20adaefecb7453fe929384674003469700df8658060ea5c1fb656"


def song_metadata_frames(path: Path) -> list[str]:
    data = path.read_bytes()
    if data[:3] != b"ID3" or data[3] not in (3, 4):
        return []
    size = sum(data[j] << (7 * (9 - j)) for j in range(6, 10))
    offset = 10
    frames = []
    while offset + 10 <= min(len(data), 10 + size):
        name = data[offset:offset + 4].decode("ascii", errors="replace")
        if name.strip("\x00") == "":
            break
        size_bytes = data[offset + 4:offset + 8]
        length = sum(v << (7 * (3 - j)) for j, v in enumerate(size_bytes)) if data[3] == 4 else int.from_bytes(size_bytes, "big")
        if length <= 0 or offset + 10 + length > size + 10:
            break
        frames.append(name)
        offset += 10 + length
    return frames


def acoustic_track(wav_path: Path) -> tuple[np.ndarray, np.ndarray, float, float]:
    with wave.open(str(wav_path), "rb") as stream:
        if stream.getnchannels() != 2 or stream.getsampwidth() != 2 or stream.getframerate() != 48000:
            raise ValueError("Expected the preserved 48 kHz stereo PCM decode from Phase 2B.")
        duration = stream.getnframes() / stream.getframerate()
        stereo = np.frombuffer(stream.readframes(stream.getnframes()), dtype="<i2").reshape(-1, 2).astype(float) / 32768
    stereo = stereo[:len(stereo) // 3 * 3].reshape(-1, 3, 2).mean(axis=1)
    center = stereo.mean(axis=1)
    side = (stereo[:, 0] - stereo[:, 1]) / 2
    rate, frame, hop = 16000, 512, 160
    window = np.hanning(frame)
    band = (np.fft.rfftfreq(frame, 1 / rate) >= 250) & (np.fft.rfftfreq(frame, 1 / rate) <= 3800)
    spectrum = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(center, frame)[::hop] * window)) ** 2
    energy = 10 * np.log10(spectrum[:, band].sum(axis=1) + 1e-8)
    smoothed = np.convolve(np.pad(energy, (10, 10), mode="edge"), np.ones(21) / 21, mode="valid")
    time = (np.arange(len(smoothed)) * hop + frame / 2) / rate
    ratio = 10 * np.log10((np.mean(center ** 2) + 1e-12) / (np.mean(side ** 2) + 1e-12))
    return time, smoothed, duration, float(ratio)


def cue_boundaries(time: np.ndarray, energy: np.ndarray, anchors: list[float], duration: float) -> list[dict]:
    """Find measured energy minima near editorial anchors; never identify sung words."""
    result = []
    for anchor in anchors:
        lo, hi = max(0, anchor - .65), min(duration, anchor + .65)
        indices = np.flatnonzero((time >= lo) & (time <= hi))
        if not len(indices):
            raise ValueError("Audio cue search window has no samples.")
        index = indices[np.argmin(energy[indices])]
        result.append({"anchor_seconds": round(anchor, 6), "cue_seconds": round(float(time[index]), 3),
                       "center_band_energy_db": round(float(energy[index]), 3),
                       "local_range_db": round(float(np.ptp(energy[indices])), 3)})
    if any(a["cue_seconds"] >= b["cue_seconds"] for a, b in zip(result, result[1:])):
        raise ValueError("Acoustic cue windows are not strictly ordered.")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "work/phase4-alignment-diagnostics.json")
    args = parser.parse_args()
    song = ROOT / "song.mp3"
    digest = hashlib.sha256(song.read_bytes()).hexdigest()
    if digest != EXPECTED_HASH:
        raise ValueError("Approved source hash mismatch.")
    wav = ROOT / "work/phase2b/B/decoded.wav"
    time, energy, duration, ratio = acoustic_track(wav)
    if abs(duration - 42.421) > 1 / 48000:
        raise ValueError("Decoded duration mismatch.")
    proposal = json.loads((ROOT / "timeline-proposal.json").read_text(encoding="utf-8-sig"))
    anchors = []
    for line in range(1, 11):
        slots = [s for s in proposal["slots"] if s["lyric_line"] == line]
        anchors.append(slots[0]["start"])
    anchors.append(duration)
    boundaries = cue_boundaries(time, energy, anchors, duration)
    windows = [{"line": i + 1, "cue_start": boundaries[i]["cue_seconds"], "cue_end": boundaries[i + 1]["cue_seconds"],
                "status": "unverified acoustic navigation only; line association comes from editorial planning"}
               for i in range(10)]
    frames = song_metadata_frames(song)
    result = {
        "song_sha256": digest, "decoded_wav_sha256": hashlib.sha256(wav.read_bytes()).hexdigest(),
        "duration_seconds": duration, "analysis_sample_rate": 16000,
        "method": "Measured center-channel 250–3800 Hz STFT energy minima, smoothed over 210 ms, within ±650 ms of each existing editorial lyric anchor.",
        "center_to_side_energy_db": round(ratio, 3),
        "asr_modules_available": {name: importlib.util.find_spec(name) is not None for name in ("whisper", "faster_whisper", "vosk", "transformers", "torch")},
        "id3_frame_types": frames, "synchronized_lyric_frame_present": "SYLT" in frames,
        "alignment_status": "UNVERIFIED: no local Hebrew speech model or synchronized lyric metadata; acoustic cues cannot identify sung words in a mixed song.",
        "review_windows": windows, "acoustic_boundaries": boundaries,
        "confirmed_lyric_timestamps": [], "human_listening_approved": False,
        "note": "No vocal stem, lexical alignment or human listening result claimed. Cue windows are preview bookmarks only, never production SRT data."
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Local acoustic analysis complete; lyric alignment unverified; 10 navigation windows, zero confirmed timestamps.")
    for item in windows:
        print(f"L{item['line']:02}: cue window {item['cue_start']:.3f}–{item['cue_end']:.3f}s (unverified)")


if __name__ == "__main__":
    main()
