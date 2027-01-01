"""Verify the actual Phase 4 film, its reviewed lyrics, and its measured edit."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

import numpy as np

from prepare_render_inputs import lyrics, make_srt, validate_review
from render_video import ROOT, FPS, SONG_HASH, media_inputs, validate_timing, verify_frames


def decode_audio(path: Path) -> np.ndarray:
    raw = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-map", "0:a:0",
        "-ac", "1", "-ar", "48000", "-f", "f32le", "-",
    ])
    return np.frombuffer(raw, dtype="<f4")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review", type=Path, default=ROOT / "work/lyric-timing-reviewed.json")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    film = ROOT / "final.mp4"
    timeline = json.loads((ROOT / "timeline.json").read_text(encoding="utf-8-sig"))
    beats = json.loads((ROOT / "beats.json").read_text(encoding="utf-8-sig"))["beats"]
    review = json.loads(args.review.read_text(encoding="utf-8-sig"))
    lines = validate_review(review, lyrics(ROOT / "lyrics.txt"), SONG_HASH, timeline["song_duration_seconds"])
    assert all(row.get("confirmed") is True for row in lines), "Unconfirmed lyric cue"
    assert (ROOT / "lyrics.srt").read_text(encoding="utf-8-sig") == make_srt(lines), "Reviewed captions differ"
    assert hashlib.sha256((ROOT / "song.mp3").read_bytes()).hexdigest() == SONG_HASH
    validate_timing(timeline, beats)
    sources = media_inputs(timeline)
    probe = verify_frames(film, timeline["frame_count"], audio=True)
    video = next(s for s in probe["streams"] if s["codec_type"] == "video")
    audio = next(s for s in probe["streams"] if s["codec_type"] == "audio")
    assert video["codec_name"] == "h264" and video["pix_fmt"] == "yuv420p"
    assert audio["codec_name"] == "aac" and film.stat().st_size < 95_000_000
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(film),
                    "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-"], check=True)
    frames = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames",
        "-show_entries", "frame=best_effort_timestamp_time", "-of", "json", str(film),
    ]))["frames"]
    stamps = [float(f["best_effort_timestamp_time"]) for f in frames]
    assert len(stamps) == timeline["frame_count"]
    timestamp_error = max(abs(t - i / FPS) for i, t in enumerate(stamps))
    assert timestamp_error < 1e-5, "Decoded timestamps are not constant 30 fps"
    source_pcm, final_pcm = decode_audio(ROOT / "song.mp3"), decode_audio(film)
    common = min(len(source_pcm), len(final_pcm))
    # The decoded soundtrack must correlate with the approved recording at zero lag.
    correlation = float(np.corrcoef(source_pcm[:common], final_pcm[:common])[0, 1])
    assert correlation > 0.98, "Soundtrack does not match the approved audio at zero lag"
    cuts = [s["start_frame"] for s in timeline["slots"][1:]]
    max_error = max(min(abs(f / FPS - b) for b in beats) for f in cuts)
    assert max_error <= 0.5 / FPS + 1e-6
    avg = {section: float(np.mean([s["duration_seconds"] for s in timeline["slots"]
                                  if s["section_proposed"] == section]))
           for section in ("Verse", "Chorus", "Outro")}
    assert avg["Chorus"] < avg["Verse"]
    report = {
        "film": film.name, "sha256": hashlib.sha256(film.read_bytes()).hexdigest(),
        "size_bytes": film.stat().st_size, "full_audio_video_decode_verified": True,
        "resolution": [video["width"], video["height"]], "fps": video["r_frame_rate"],
        "decoded_frame_count": len(stamps), "max_cfr_timestamp_error_seconds": timestamp_error,
        "video_duration_seconds": float(video["duration"]), "audio_duration_seconds": float(audio["duration"]),
        "audio_video_difference_ms": abs(float(video["duration"]) - float(audio["duration"])) * 1000,
        "approved_song_sha256": SONG_HASH, "approved_song_decoded_samples_48k": len(source_pcm),
        "final_audio_decoded_samples_48k": len(final_pcm), "audio_waveform_zero_lag_correlation": correlation,
        "distinct_credited_source_count": len(sources), "reviewed_subtitles": len(lines),
        "reviewer": review["reviewer"], "review_click_track_confirmed": review["click_track_reviewed"],
        "interior_cuts": len(cuts), "maximum_beat_cut_error_frames": max_error * FPS,
        "maximum_beat_cut_error_ms": max_error * 1000, "average_shot_seconds_by_section": avg,
    }
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
