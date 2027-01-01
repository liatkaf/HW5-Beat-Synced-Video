"""Build actual-media rough timeline or final reviewed timeline, never invent lyric timestamps."""
from __future__ import annotations

import argparse
import copy
import csv
import json
from pathlib import Path

from prepare_render_inputs import lyrics, validate_review, retime, make_srt
from render_video import ROOT, SONG_HASH, digest, validate_timing, media_inputs

# Substantial fictional visible display compositions, chosen after production scene generation.
# This 900x650 region covers about 28% of the 1080p frame throughout each assigned shot.
RECT = [990, 180, 900, 650]


def build(proposal: dict, approved: dict, records: list[dict], review: dict | None = None) -> tuple[dict, str | None]:
    beats = json.loads((ROOT / "beats.json").read_text(encoding="utf-8-sig"))["beats"]
    if digest(ROOT / "song.mp3") != SONG_HASH:
        raise ValueError("Approved production song changed.")
    sources = {i["scene_id"]: i for i in approved["sources"] if i["approval_status"] == "approved"}
    acquired = {r["scene_id"]: r for r in records}
    if len(sources) != 8 or set(acquired) != set(sources):
        raise ValueError("Eight actual approved source files are required; no placeholders.")
    if review is None:
        timeline = copy.deepcopy(proposal)
        timeline.update(proposal_only=True, approval_status="rough-approved",
                        timing_status="provisional editorial beat-aligned rough; sung timing not verified")
        subtitle = None
        timeline["subtitles"]["status"] = "pending human timing; no subtitles in rough"
    else:
        lines = validate_review(review, lyrics(ROOT / "lyrics.txt"), SONG_HASH, proposal["song_duration_seconds"])
        timeline = retime(proposal, lines, beats)
        timeline.update(proposal_only=False, approval_status="approved",
                        timing_status="verified human playback review imported; actual media verified")
        subtitle = make_srt(lines)
        timeline["subtitles"]["status"] = "human playback review imported; rendered RTL still requires visual inspection"
    timeline["render_policy"]["render_status"] = "actual media mapped; rendering pending"
    for slot in timeline["slots"]:
        scene = slot["scene_id"]
        scene_path = f"work/phase4-scenes/{scene}.png"
        if not (ROOT / scene_path).is_file():
            raise FileNotFoundError(f"Original production frame missing: {scene}")
        slot["clip"] = scene_path
        slot["clip_in"] = 0.0
        slot["motion"] = "pull" if scene in ("S07", "S11", "S16") else "push"
        slot["muted_source_audio"] = True
        slot["stock_layers"] = []
        slot["source_status"] = "local original generated production still with motion; not counted as licensed video"
        if scene in ("S06", "S13"):
            slot.update(secondary_clip=scene_path, secondary_clip_in=0.0, primary_crop="left", secondary_crop="right")
        if scene in sources:
            source,record = sources[scene],acquired[scene]
            if (record["video_id"] != source["video_id"] or record.get("full_decode_verified") is not True or
                    digest(ROOT / record["clip"]) != record["sha256"]):
                raise ValueError(f"Acquired source evidence mismatch for {scene}.")
            if record["duration_seconds"] + 1/30 < slot["duration_seconds"]:
                raise ValueError(f"Verified source too short for actual scene {scene}.")
            slot["stock_layers"] = [{"clip": record["clip"], "clip_in": 0.0, "rect": RECT.copy(), "approved_source_id": source["clip_id"]}]
            slot["source_status"] = "actual approved decoded licensed video in substantial visible fictional display, original still base"
        # Historic optional layers were proposal metadata, now replace with actual render inputs.
        slot["layers"] = []
    ui_path=ROOT/"work/phase4-ui-overlay-proposal.json"
    overlays=copy.deepcopy(json.loads(ui_path.read_text(encoding="utf-8-sig"))["ui_overlays"])
    stock_card_rows: dict[str, int] = {}
    for item in overlays:
        if item["scene_id"] in sources:
            scene = item["scene_id"]
            row = stock_card_rows.get(scene, 0)
            stock_card_rows[scene] = row + 1
            y = 675 + row * 70
            item["from_position"] = [1030, y]
            item["to_position"] = [1080, y]
        elif item["scene_id"]=="S06":
            item["from_position"]=[70,815];item["to_position"]=[120,815]
        elif item["scene_id"]=="S16":
            item["text"]="ENTER  •  ONE MORE PROMPT"
            item["from_position"]=[540,810];item["to_position"]=[590,810]
        if item["scene_id"]=="S15":
            item["countdown"]=True
    timeline["ui_overlays"]=overlays
    timeline["stock_video_count"]=len(acquired)
    timeline["stock_qualification_note"]="Eight actual licensed distinct moving footage sources, prominent fictional display compositions; lecturer composite counting not independently confirmed."
    validate_timing(timeline,beats,rough=review is None)
    media_inputs(timeline)
    return timeline,subtitle


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--review",type=Path)
    args=ap.parse_args()
    proposal=json.loads((ROOT/"timeline-proposal.json").read_text(encoding="utf-8-sig"))
    approval=json.loads((ROOT/"work/phase4-approved-sources.json").read_text(encoding="utf-8-sig"))
    records=json.loads((ROOT/"work/phase4-acquired-source-evidence.json").read_text(encoding="utf-8-sig"))
    review=json.loads(args.review.read_text(encoding="utf-8-sig")) if args.review else None
    timeline,subtitle=build(proposal,approval,records,review)
    destination=ROOT/("timeline.json" if review is not None else "timeline-rough.json")
    output=json.dumps(timeline,ensure_ascii=False,indent=2)+"\n"
    if destination.exists():
        if destination.read_text(encoding="utf-8-sig")!=output:
            raise FileExistsError("Existing timeline differs; preserve and review before replacing.")
    else:destination.write_text(output,encoding="utf-8")
    if subtitle is not None:
        dest=ROOT/"lyrics.srt"
        if dest.exists() and dest.read_text(encoding="utf-8-sig")!=subtitle:
            raise FileExistsError("Existing subtitle file differs; preserve and inspect.")
        if not dest.exists():dest.write_text(subtitle,encoding="utf-8")
    print(f"Prepared {destination.name} with eight actual licensed source clips; subtitles: {'reviewed' if subtitle else 'pending'}.")


if __name__=="__main__":
    main()
