"""Specific regression tests for local acoustic review cue preparation."""
import sys
import unittest
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from analyze_lyric_review import cue_boundaries, song_metadata_frames
from render_video import ui_overlay_events


class AcousticCueTests(unittest.TestCase):
    def test_selects_measured_minima_near_anchors(self):
        time = np.arange(0, 5.01, .01)
        energy = np.ones(len(time)) * 10
        energy[103] = 0
        energy[296] = 1
        result = cue_boundaries(time, energy, [1, 3], 5)
        self.assertEqual([r["cue_seconds"] for r in result], [1.03, 2.96])

    def test_rejects_non_increasing_cues(self):
        time = np.arange(0, 5.01, .01)
        energy = np.ones(len(time))
        energy[100] = 0
        with self.assertRaises(ValueError):
            cue_boundaries(time, energy, [1, 1.1], 5)

    def test_song_metadata_does_not_fabricate_synchronized_lyrics(self):
        actual = ROOT / "song.mp3"
        if not actual.exists():
            self.skipTest("Approved local audio excluded from public repository.")
        frames = song_metadata_frames(actual)
        self.assertIn("USLT", frames)
        self.assertNotIn("SYLT", frames)


class OverlayTests(unittest.TestCase):
    def test_scene_relative_motion(self):
        timeline = {"slots": [{"scene_id": "S02", "start_frame": 30, "end_frame": 90}],
                    "ui_overlays": [{"scene_id": "S02", "text": "NEW ASSIGNMENT", "start_fraction": .25,
                                     "end_fraction": .75, "from_position": [60, 340], "to_position": [125, 365]}]}
        event = ui_overlay_events(timeline)[0]
        self.assertIn("0:00:01.50,0:00:02.50", event)
        self.assertIn("move(60,340,125,365)", event)

    def test_overlay_rejects_unsafe_geometry(self):
        timeline = {"slots": [{"scene_id": "S02", "start_frame": 0, "end_frame": 60}],
                    "ui_overlays": [{"scene_id": "S02", "text": "TEST", "start_fraction": 0,
                                     "end_fraction": 1, "from_position": [0, 1000], "to_position": [30, 400]}]}
        with self.assertRaises(ValueError):
            ui_overlay_events(timeline)


if __name__ == "__main__":
    unittest.main()
