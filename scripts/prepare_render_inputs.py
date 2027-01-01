"""Prepare real subtitle and frame timing after the student submits a listening review."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FPS = 30
DURATION = 42.421


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def lyrics(path: Path) -> list[dict]:
    result = []
    section = ""
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1]
        elif line.strip():
            result.append({"line": len(result) + 1, "section": section, "text": line.strip()})
    return result


def validate_review(review: dict, expected: list[dict], song_hash: str, duration: float) -> list[dict]:
    if review.get("song_sha256") != song_hash:
        raise ValueError("Review belongs to a different audio file.")
    if not review.get("review_complete") or not str(review.get("reviewer", "")).strip():
        raise ValueError("A named human review must be completed.")
    if review.get("click_track_reviewed") is not True:
        raise ValueError("Click-track review has not been confirmed.")
    lines = review.get("lines", [])
    if len(lines) != len(expected):
        raise ValueError("The review must contain all approved lyric lines.")
    previous = 0.0
    for row, approved in zip(lines, expected):
        if any(row.get(key) != approved[key] for key in ("line", "section", "text")):
            raise ValueError("Reviewed lyrics differ from the approved text.")
        start, end = row.get("start"), row.get("end")
        if any(type(t) not in (int, float) or not math.isfinite(t) for t in (start, end)):
            raise ValueError(f"Missing or invalid timing on line {row['line']}.")
        if not 0 <= previous <= start < end <= duration:
            raise ValueError(f"Incorrect lyric order or duration on line {row['line']}.")
        if round(start * 1000) >= round(end * 1000):
            raise ValueError(f"Line {row['line']} vanishes at SRT precision.")
        previous = end
    return lines


def srt_time(seconds: float) -> str:
    ms = round(seconds * 1000)
    hours, ms = divmod(ms, 3600000)
    minutes, ms = divmod(ms, 60000)
    seconds_int, ms = divmod(ms, 1000)
    return f"{hours:02}:{minutes:02}:{seconds_int:02},{ms:03}"


def make_srt(lines: list[dict]) -> str:
    return "\n\n".join(
        f"{row['line']}\n{srt_time(row['start'])} --> {srt_time(row['end'])}\n{row['text']}"
        for row in lines
    ) + "\n"


def align_cuts(desired: list[float], beats: list[float], duration: float, fps: int) -> list[tuple[int, float]]:
    """Choose strictly increasing beat frames with minimum total squared distance."""
    if not desired:
        return []
    candidates = []
    for time in beats:
        frame = round(time * fps)
        if 0 < frame < round(duration * fps) and (not candidates or frame > candidates[-1][0]):
            candidates.append((frame, time))
    if len(candidates) < len(desired):
        raise ValueError("Too few distinct supported beat frames.")
    states = {i: ((frame / fps - desired[0]) ** 2, [i]) for i, (frame, _) in enumerate(candidates)}
    for target in desired[1:]:
        updated = {}
        for i, (frame, _) in enumerate(candidates):
            earlier = [state for j, state in states.items() if j < i]
            if earlier:
                cost, path = min(earlier, key=lambda state: state[0])
                updated[i] = (cost + (frame / fps - target) ** 2, path + [i])
        states = updated
    if not states:
        raise ValueError("Could not align all cuts.")
    return [candidates[i] for i in min(states.values(), key=lambda state: state[0])[1]]


def retime(proposal: dict, lines: list[dict], beats: list[float]) -> dict:
    """Keep shot order and per-line associations; derive absolute intended cuts from review."""
    slots = proposal["slots"]
    desired = []
    for index, slot in enumerate(slots[1:], 1):
        line = slot["lyric_line"]
        current = lines[line - 1]
        previous = slots[index - 1]["lyric_line"]
        if previous != line:
            desired.append(current["start"])
        else:
            same = [s for s in slots if s["lyric_line"] == line]
            ordinal = sum(s["lyric_line"] == line for s in slots[:index])
            next_start = lines[line]["start"] if line < len(lines) else DURATION
            desired.append(current["start"] + (next_start - current["start"]) * ordinal / len(same))
    aligned = align_cuts(desired, beats, DURATION, FPS)
    positions = [(0, None), *aligned, (round(DURATION * FPS), None)]
    output = json.loads(json.dumps(proposal))
    for index, slot in enumerate(output["slots"]):
        start, start_beat = positions[index]
        end, end_beat = positions[index + 1]
        slot.update(start=start / FPS, end=end / FPS, start_frame=start, end_frame=end,
                    duration_frames=end - start, duration_seconds=(end - start) / FPS,
                    start_beat_seconds=start_beat, end_beat_seconds=end_beat,
                    start_beat_index=beats.index(start_beat) + 1 if start_beat is not None else None,
                    end_beat_index=beats.index(end_beat) + 1 if end_beat is not None else None)
        for layer in slot.get("layers", []):
            layer.update(start_frame=start, end_frame=end)
    by_scene = {s["scene_id"]: s for s in output["slots"]}
    for keyframe, scene in zip(output["token_meter"]["keyframes"], ["S01", "S05", "S08", "S10", "S12", "S15", "S16"]):
        keyframe["frame"] = by_scene[scene]["start_frame"]
    output["transition"]["center_frame"] = by_scene[output["transition"]["at_scene"]]["start_frame"]
    section_ranges = {}
    for row in lines:
        section = section_ranges.setdefault(row["section"], {"section": row["section"], "start": row["start"], "end": row["end"]})
        section["end"] = row["end"]
    output["verified_lyric_sections"] = list(section_ranges.values())
    output["subtitles"]["status"] = "human-reviewed timing imported"
    output["timing_status"] = "human-reviewed lyric boundaries; media and final rendering pending"
    output["approval_status"] = "creative approved; production media pending"
    output["proposal_only"] = True
    chorus = [s["duration_seconds"] for s in output["slots"] if s["section_proposed"] == "Chorus"]
    verse = [s["duration_seconds"] for s in output["slots"] if s["section_proposed"] == "Verse"]
    if sum(chorus) / len(chorus) >= sum(verse) / len(verse):
        raise ValueError("Reviewed chorus does not have faster pacing; adjust shot allocations.")
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path)
    parser.add_argument("--output", type=Path, default=ROOT / "work/phase4-reviewed")
    args = parser.parse_args()
    review = read_json(args.review)
    song_hash = hashlib.sha256((ROOT / "song.mp3").read_bytes()).hexdigest()
    lines = validate_review(review, lyrics(ROOT / "lyrics.txt"), song_hash, DURATION)
    result = retime(read_json(ROOT / "timeline-proposal.json"), lines, read_json(ROOT / "beats.json")["beats"])
    args.output.mkdir(parents=True, exist_ok=False)
    (args.output / "lyric-timing-reviewed.json").write_text(json.dumps(review, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (args.output / "lyrics.srt").write_text(make_srt(lines), encoding="utf-8")
    (args.output / "timeline-reviewed.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Verified-review subtitle and beat-timing drafts saved. Final timeline still requires actual media.")


if __name__ == "__main__":
    main()
