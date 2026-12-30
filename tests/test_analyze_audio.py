"""Regression tests using synthetic timing pulses only; no lecturer audio is needed."""

import contextlib
import io
import json
import math
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

import numpy as np

from scripts.analyze_audio import analyze, click_mix, load_audio, main, validate_beats


def pulse_train(rate: int, duration: float, bpm: float, offset: float = 0.0) -> np.ndarray:
    samples = np.zeros(round(rate * duration), dtype=np.float32)
    t = np.arange(round(rate * 0.035)) / rate
    pulse = (0.65 * np.cos(2 * np.pi * 120 * t) * np.exp(-t * 110)).astype(np.float32)
    for index in range(math.ceil((duration - offset) * bpm / 60)):
        start = round((offset + index * 60 / bpm) * rate)
        count = min(len(pulse), len(samples) - start)
        if count > 0:
            samples[start:start + count] += pulse[:count]
    return samples


class SchemaTests(unittest.TestCase):
    def test_valid_schema_and_opening_zero(self):
        validate_beats({"bpm": 100, "beats": [0, 0.6, 1.2]}, 1.8)

    def test_reject_invalid_fields(self):
        for data in ({}, {"bpm": "100", "beats": [0]}, {"bpm": 100, "beats": [0], "extra": True},
                     {"bpm": True, "beats": [0]}, {"bpm": float("nan"), "beats": [0]},
                     {"bpm": 59, "beats": [0]}, {"bpm": 201, "beats": [0]}, {"bpm": 100, "beats": None}):
            with self.subTest(data=data), self.assertRaises(ValueError):
                validate_beats(data, 2)

    def test_empty_array(self):
        with self.assertRaises(ValueError):
            validate_beats({"bpm": 100, "beats": []}, 2)

    def test_non_monotonic_or_duplicate(self):
        for beats in ([0, 0.6, 0.3], [0, 0.6, 0.6]):
            with self.subTest(beats=beats), self.assertRaises(ValueError):
                validate_beats({"bpm": 100, "beats": beats}, 2)

    def test_duration_boundaries_and_nonfinite_values(self):
        for invalid in (-0.0001, 2, 2.0001, float("inf"), float("nan"), True, "0.6"):
            with self.subTest(beat=invalid), self.assertRaises(ValueError):
                validate_beats({"bpm": 100, "beats": [invalid]}, 2)
        validate_beats({"bpm": 100, "beats": [0, 1.999999]}, 2)
        for duration in (0, -1, float("inf"), float("nan"), True, "2"):
            with self.subTest(duration=duration), self.assertRaises(ValueError):
                validate_beats({"bpm": 100, "beats": [0]}, duration)


class AnalysisTests(unittest.TestCase):
    def test_detect_known_120_bpm_from_zero(self):
        rate = 16000
        samples = pulse_train(rate, 10, 120)
        result, diagnostics = analyze(samples, rate)
        self.assertAlmostEqual(result["bpm"], 120, delta=0.5)
        self.assertEqual(len(result["beats"]), 20)
        self.assertEqual(result["beats"][0], 0)
        self.assertLess(max(abs(actual - expected) for actual, expected in zip(result["beats"], np.arange(20) / 2)), 1 / 30)
        self.assertLessEqual(diagnostics["max_frame_quantization_error_ms"], 1000 / 60)

    def test_delayed_intro_at_another_tempo(self):
        rate = 16000
        samples = pulse_train(rate, 10, 90, offset=0.25)
        result, diagnostics = analyze(samples, rate, bpm_hint=90)
        self.assertAlmostEqual(result["bpm"], 90, delta=0.5)
        self.assertAlmostEqual(result["beats"][0], 0.25, delta=1 / 30)
        self.assertGreater(diagnostics["opening_beats_first_5s"], 0)
        self.assertEqual(len(result["beats"]), 15)

    def test_candidate_review_never_invents_consecutive_missing_beats(self):
        rate = 16000
        samples = pulse_train(rate, 12, 120)
        samples[round(4.9 * rate):round(5.9 * rate)] = 0
        with self.assertRaisesRegex(ValueError, "Consecutive unsupported beats"):
            analyze(samples, rate)
        result, diagnostics = analyze(samples, rate, candidate_review=True)
        self.assertTrue(diagnostics["review_required"])
        self.assertEqual(diagnostics["unsupported_interior_positions"], 2)
        self.assertEqual(diagnostics["beat_status_counts"]["interpolated_review"], 0)
        self.assertEqual(len(result["beats"]), 22)
        self.assertFalse(any(4.9 <= beat < 5.9 for beat in result["beats"]))

    def test_invalid_audio(self):
        for samples, rate in ((np.array([]), 16000), (np.zeros(64000), 16000), (np.ones(10), 16000),
                              (np.array([float("nan")]), 16000), (np.ones((3, 3)), 16000), (np.ones(100), 0)):
            with self.subTest(rate=rate, size=samples.size), self.assertRaises(ValueError):
                analyze(samples, rate)
        with self.assertRaises(ValueError):
            analyze(pulse_train(16000, 6, 100), 16000, fps=0)
        with self.assertRaises(ValueError):
            analyze(pulse_train(16000, 6, 100), 16000, bpm_hint=30)

    def test_click_track_absolute_sample_positions_and_last_sample(self):
        rate = 16000
        samples = np.zeros(rate, dtype=np.float32)
        beats = {"bpm": 120, "beats": [0, 0.5, (rate - 1) / rate]}
        mixed = click_mix(samples, rate, beats)
        self.assertEqual(len(mixed), len(samples))
        for start in (0, 8000, rate - 1):
            self.assertAlmostEqual(mixed[start], 0.25)
        self.assertEqual(mixed[7999], 0)

    def test_wav_and_cli_outputs(self):
        rate = 16000
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "pulses.wav"
            samples = pulse_train(rate, 8, 120)
            with wave.open(str(source), "wb") as output:
                output.setnchannels(1)
                output.setsampwidth(2)
                output.setframerate(rate)
                output.writeframes(np.rint(samples * 32767).astype("<i2").tobytes())
            original = source.read_bytes()
            decoded, decoded_rate, decoder = load_audio(source)
            self.assertEqual((len(decoded), decoded_rate, decoder), (len(samples), rate, "PCM WAV"))
            out = root / "analysis"
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main([str(source), "--output-dir", str(out), "--click-track", str(out / "click.wav")]), 0)
            data = json.loads((out / "beats.json").read_text(encoding="utf-8"))
            validate_beats(data, 8)
            self.assertTrue((out / "beats.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))
            diagnostics = json.loads((out / "beat-analysis.json").read_text(encoding="utf-8"))
            self.assertEqual(diagnostics["click_validation"]["click_count"], len(data["beats"]))
            self.assertEqual(diagnostics["click_validation"]["max_click_start_error_samples"], 0)
            with wave.open(str(out / "click.wav"), "rb") as click:
                self.assertEqual(click.getnframes() / click.getframerate(), 8)
            self.assertEqual(source.read_bytes(), original)

    def test_missing_input_and_conflicting_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "missing.wav"
            with self.assertRaises(ValueError):
                load_audio(source)
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main([str(source), "--output-dir", directory]), 1)
                self.assertEqual(main([str(source), "--output-dir", directory, "--waveform", str(source)]), 1)

    def test_compressed_decoder_contract_and_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "decoder-input.mp3"
            source.write_bytes(b"synthetic decoder stub, not actual music")
            pcm = np.array([0.25, -0.25, 0.5], dtype="<f4")
            with patch("scripts.analyze_audio.subprocess.run", return_value=subprocess.CompletedProcess([], 0, pcm.tobytes(), b"")) as run:
                samples, rate, decoder = load_audio(source)
                self.assertTrue(np.array_equal(samples, pcm))
                self.assertEqual((rate, decoder), (44100, "FFmpeg mono PCM"))
                command = run.call_args.args[0]
                self.assertEqual(command[0], "ffmpeg")
                self.assertIn(str(source), command)
                self.assertEqual(command[-1], "pipe:1")
            with patch("scripts.analyze_audio.subprocess.run", return_value=subprocess.CompletedProcess([], 1, b"", b"invalid")):
                with self.assertRaises(ValueError):
                    load_audio(source)
            with patch("scripts.analyze_audio.subprocess.run", side_effect=FileNotFoundError):
                with self.assertRaises(ValueError):
                    load_audio(source)

    def test_practice_artifacts_cannot_use_production_path(self):
        project = Path(__file__).resolve().parents[1]
        with contextlib.redirect_stderr(io.StringIO()) as output:
            status = main([str(project / "practice" / "unused.wav"), "--output-dir", str(project)])
        self.assertEqual(status, 1)
        self.assertIn("Practice outputs must remain", output.getvalue())


if __name__ == "__main__":
    unittest.main()
