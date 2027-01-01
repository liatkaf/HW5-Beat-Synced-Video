"""Tests use synthetic boundary fixtures only; no real production timing is inferred."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import prepare_render_inputs as prepare
import render_video as render


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.lyrics = prepare.lyrics(ROOT / "lyrics.txt")
        self.review = {
            "song_sha256": "fixture", "review_complete": True,
            "reviewer": "TEST FIXTURE", "click_track_reviewed": True,
            "lines": [{**row, "start": i * 4.0, "end": i * 4.0 + 3.0}
                      for i, row in enumerate(self.lyrics)],
        }

    def test_valid_fixture(self):
        lines = prepare.validate_review(self.review, self.lyrics, "fixture", 42.421)
        self.assertEqual(len(lines), 10)
        self.assertIn("00:00:36,000 --> 00:00:39,000", prepare.make_srt(lines))

    def test_unapproved_review(self):
        self.review["review_complete"] = False
        with self.assertRaises(ValueError):
            prepare.validate_review(self.review, self.lyrics, "fixture", 42.421)

    def test_hash_mismatch(self):
        with self.assertRaises(ValueError):
            prepare.validate_review(self.review, self.lyrics, "different", 42.421)

    def test_invalid_line_bounds(self):
        self.review["lines"][0]["end"] = 43
        with self.assertRaises(ValueError):
            prepare.validate_review(self.review, self.lyrics, "fixture", 42.421)

    def test_overlapping_lines(self):
        self.review["lines"][1]["start"] = 2
        with self.assertRaises(ValueError):
            prepare.validate_review(self.review, self.lyrics, "fixture", 42.421)

    def test_lyrics_mismatch(self):
        self.review["lines"][0]["text"] = "different"
        with self.assertRaises(ValueError):
            prepare.validate_review(self.review, self.lyrics, "fixture", 42.421)

    def test_cut_order(self):
        cuts = prepare.align_cuts([1.3, 1.31, 2.01], [.5, 1, 1.5, 2, 2.5], 3, 30)
        self.assertEqual(len(cuts), 3)
        self.assertEqual(sorted(set(x[0] for x in cuts)), [x[0] for x in cuts])

    def test_insufficient_beats(self):
        with self.assertRaises(ValueError):
            prepare.align_cuts([1, 2], [1], 3, 30)


class RenderTests(unittest.TestCase):
    def setUp(self):
        self.proposal = json.loads((ROOT / "timeline-proposal.json").read_text(encoding="utf-8-sig"))
        self.beats = json.loads((ROOT / "beats.json").read_text(encoding="utf-8-sig"))["beats"]

    def test_reject_proposal(self):
        with self.assertRaises(ValueError):
            render.validate_timing(self.proposal, self.beats)

    def fixture(self):
        # Simulates the shape of a finalized timeline solely for validation tests.
        value = copy.deepcopy(self.proposal)
        value.update(proposal_only=False, approval_status="approved")
        return value

    def test_rtl_render_copy_preserves_text_and_timestamps(self):
        original = "1\n00:00:00,000 --> 00:00:02,000\nLIVNAT וליאת\n"
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "lyrics.srt"
            target = Path(directory) / "lyrics-rtl.srt"
            source.write_text(original, encoding="utf-8")
            render.write_rtl_subtitles(source, target)
            rendered = target.read_text(encoding="utf-8")
            self.assertEqual(rendered.splitlines()[2], "\u202bLIVNAT וליאת\u202c")
            self.assertEqual(rendered.replace("\u202b", "").replace("\u202c", ""), original)
            self.assertEqual(source.read_text(encoding="utf-8"), original)

    def test_existing_proposal_frame_math(self):
        render.validate_timing(self.fixture(), self.beats)

    def test_cut_gap(self):
        value = self.fixture()
        value["slots"][1]["start_frame"] += 1
        with self.assertRaises(ValueError):
            render.validate_timing(value, self.beats)

    def test_token_sequence(self):
        value = self.fixture()
        value["token_meter"]["keyframes"][-1]["level"] = 3
        with self.assertRaises(ValueError):
            render.validate_timing(value, self.beats)

    def test_camera_filter_has_exact_frame_count(self):
        graph = render.normalize(0, Path("scene.png"), 60, 1920, 1080, "base", "push")
        self.assertIn("d=60", graph)
        self.assertIn("trim=end_frame=60", graph)


if __name__ == "__main__":
    unittest.main()
