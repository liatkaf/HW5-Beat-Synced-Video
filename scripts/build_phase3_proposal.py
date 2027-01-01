"""Build and validate the pre-approval Phase 3 storyboard and timeline proposal."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FPS = 30
SONG_SHA = "91dcc65a90a20adaefecb7453fe929384674003469700df8658060ea5c1fb656"

# Absolute supported beat timestamps, selected for a provisional narrative order.
# The lyric associations are planning suggestions, never measured vocal timings.
SCENES = [
    (4.170, 1, "Verse", "Arrive at 15:00", "Warm classroom arrival; clock and laptop open; title over negative space.", "Both", "Wide establishing, gentle push", "Excited", "Optimism", "Walk in, settle at recurring desks", "title", "stock-01", "university classroom animated wall clock"),
    (7.726, 2, "Verse", "Assignment mountain", "A small assignment card multiplies into a tall stack of paper and task cards; preserve upper-left space until the title exits.", "Both", "Medium desk two-shot", "Confused", "Escalating workload", "Cards unfold, stack grows; Livnat takes notes", "task cards; title exit", "stock-02", "notebook paper writing crumple"),
    (10.786, 3, "Verse", "This cannot be", "Liat leans toward the screen and whispers in disbelief; Livnat pauses.", "Liat; Livnat background", "Close-up Liat, shallow depth", "Disbelief", "Personal comic reaction", "Eyebrows lift, hand grasps temple", "none", None, "animated student frustrated reaction"),
    (13.820, 4, "Verse", "Hallucinating model", "PROMPT LAB confidently outputs absurd geometric results; task window says THINKING... STILL.", "Both", "Over-shoulder screen detail", "Confused", "Absurd AI failure", "Fictional output tumbles out of window", "error card", "stock-03", "abstract floating 3D shapes"),
    (16.840, 4, "Verse", "Brain freeze", "Both freeze in the same university desk set as amber light becomes cool navy.", "Both", "Medium symmetric two-shot", "Exhausted", "Build to chorus", "Slow freeze pose, window glow changes", "token meter 4/5", "stock-04", "abstract cube motion dark"),
    (18.876, 5, "Chorus", "Two screens", "Same fictional error on two sides: Liat holds her head, Livnat types determinedly.", "Both", "Split screen matched eyeline", "Frustrated; determined", "Contrast", "Independent reaction animation", "split screen; token meter 4/5", None, "split screen student animated coding"),
    (20.744, 5, "Chorus", "Separate desks", "Paired desk perspectives match; both screens show the same task with different progress.", "Both", "Medium alternating profiles", "Focused", "Parallel effort", "Fingers type; task cards advance", "paired windows", "stock-05", "digital information animation"),
    (22.898, 6, "Chorus", "Give everything", "Both pour effort into assignments; notebooks and work cards orbit in a restrained gag.", "Both", "Wide overhead desk composition", "Determined", "Shared persistence", "Cards and pencil move rhythmically", "token meter 3/5", None, "animated assignment desk overhead"),
    (24.912, 6, "Chorus", "Polished version", "A neat original fictional document receives a gleaming completion check, then another task appears.", "Livnat; Liat reaction", "Close detail screen then reaction", "Hopeful then startled", "Momentary victory", "Document lifts, progress ticks", "fictional check card", None, "animated digital document completion"),
    (26.896, 7, "Chorus", "Prompt flood", "Prompt cards pour across the screen and curl around the students in comic waves.", "Both", "Medium wide slightly tilted", "Overwhelmed", "Visual chaos", "3D cards cascade with motion blur restrained", "prompt windows; token meter 2/5", "stock-06", "3D abstract cubes loop"),
    (28.940, 7, "Chorus", "Coffee island", "A coffee cup becomes a tiny safe island amid floating cards; Livnat types rapidly.", "Livnat; Liat background", "Detail close-up with rack focus", "Determined", "Visual metaphor", "Cup steam, cards move, hands type", "prompt cards", None, "animated coffee cup study desk"),
    (30.944, 8, "Chorus", "Screen flicker", "Original PROMPT LAB display shows a red 'REPLY NOT READY' warning and controlled flicker.", "Both reflections", "Over-shoulder close detail", "Alarmed", "Technology refuses", "Window pulses once, fake cursor stalls", "fictional error; token meter 1/5", "stock-07", "abstract digital glitch animation"),
    (32.950, 8, "Chorus", "Different reactions", "Matching split screen: Liat throws hands up, Livnat keeps tapping with concentration.", "Both", "Split screen matched close-ups", "Frustrated; determined", "Comic contrast", "One exaggerated reaction and steady typing", "split screen", None, "split screen animated students"),
    (33.936, 8, "Chorus", "Frozen cursor", "One close detail of the frozen cursor; last token flickers gently, no response.", "Hands only", "Extreme detail", "Stalled", "Rhythmic punchline", "Cursor stops, final block pulses", "token meter 1/5", None, "animated cursor frozen screen"),
    (38.446, 9, "Outro", "Deadline", "The fictional deadline countdown crowds the desks, papers pile up and both type rapidly.", "Both", "Medium push toward both", "Exhausted", "Climax", "Countdown shrinks, warm amber returns at edge", "deadline; token meter 0/5", "stock-08", "clock numbers animation tunnel"),
    (None, 10, "Outro", "One more prompt", "They look together toward a new prompt; a single amber token icon bounces into the empty meter. Both smile and press ENTER together.", "Both", "Warm close two-shot then hold", "Determined", "Affectionate hopeful payoff", "One symbolic token appears, shared press; hold to song end", "fictional token 1/5; end hold", None, "animated students hopeful final prompt"),
]


def frame(seconds: float) -> int:
    return math.floor(seconds * FPS + 0.5)


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def main() -> None:
    data = read_json(ROOT / "beats.json")
    analysis = read_json(ROOT / "artifacts/beat-analysis.json")
    beats = data["beats"]
    duration = analysis["duration_seconds"]
    assert hashlib.sha256((ROOT / "song.mp3").read_bytes()).hexdigest() == SONG_SHA
    assert len(beats) == 80 and duration == 42.421 and data["bpm"] == 119.0876
    unsupported = analysis["unsupported_interior_grid_seconds"] + analysis["unsupported_boundary_grid_seconds"]
    lyric_lines = [line for line in (ROOT / "lyrics.txt").read_text(encoding="utf-8-sig").splitlines() if line.strip() and not line.startswith("[")]
    assert len(lyric_lines) == 10
    slots = []
    shots = []
    previous = 0.0
    for i, (end, lyric, section, title, description, chars, camera, expression, emotion, animation, overlay, stock, search) in enumerate(SCENES, 1):
        terminal = end is None
        end = duration if terminal else end
        assert terminal or end in beats
        start_frame, end_frame = frame(previous), frame(end)
        start, stop = start_frame / FPS, end_frame / FPS
        clip_id = f"AN{i:02d}"
        transition = "amber_flash_to_navy" if i == 6 else "cut"
        timing = {"start": round(start, 9), "end": round(stop, 9), "start_frame": start_frame, "end_frame": end_frame,
                  "duration_frames": end_frame - start_frame, "duration_seconds": round((end_frame-start_frame)/FPS, 9),
                  "start_beat_index": beats.index(previous)+1 if previous in beats else None,
                  "end_beat_index": beats.index(end)+1 if not terminal else None,
                  "start_beat_seconds": previous if previous in beats else None,
                  "end_beat_seconds": end if not terminal else None}
        shot = {"scene_id": f"S{i:02d}", "clip_id": clip_id, "title": title, "section_proposed": section,
                "lyric_line": lyric, "lyric_text": lyric_lines[lyric-1], **timing,
                "visual": description, "characters": chars, "camera": camera, "expression": expression,
                "emotional_purpose": emotion, "animation": animation, "overlay": overlay, "transition": transition,
                "proposed_media": "Original student-directed 3D animation, proposed (not created)",
                "proposed_creator": "Liat, with Codex-assisted planning/production; actual creation record pending",
                "source_provenance": "Planned original project motion clip; no source file yet", "optional_stock_insert_id": stock,
                "english_search": search, "required_source_duration_seconds": round((end_frame-start_frame)/FPS + .25, 3),
                "license_status": "Pending creation/rights record and lecturer confirmation of qualifying animation category",
                "relevant_restrictions": "No personal photos, proprietary characters or unapproved assets; source audio muted",
                "proposed_use": "Primary animated scene; approved external footage only as optional framed screen insert",
                "approval_status": "pending", "timing_confidence": "Supported-beat cut proposal; lyric and section alignment unverified"}
        shots.append(shot)
        layers = []
        if i in (6, 13):
            layers.append({"type":"split_screen", "start_frame":start_frame, "end_frame":end_frame,
                           "sources":[{"clip":f"clips/{clip_id}-L.mp4","clip_in":0.0,"role":"Liat","mute":True},
                                      {"clip":f"clips/{clip_id}-R.mp4","clip_in":0.0,"role":"Livnat","mute":True}],
                           "layout":"side_by_side", "divider_color":"#20283E", "source_status":"not created"})
        if overlay != "none":
            layers.append({"type":"planned_graphical_overlay", "description":overlay,"start_frame":start_frame,"end_frame":end_frame,"duration_neutral":True})
        if stock:
            layers.append({"type":"optional_framed_stock_insert", "candidate_id":stock, "start_frame":start_frame,"end_frame":end_frame,"mute":True,"approval_status":"pending"})
        slots.append({"id": i, **timing, "clip": f"clips/{clip_id}.mp4", "clip_in": 0.0,
                      "transition": transition, "why": emotion, "scene_id": shot["scene_id"], "muted_source_audio": True,
                      "section_proposed": section, "lyric_line": lyric, "layers": layers, "source_status": "not acquired"})
        previous = end
    cut_errors = [abs(s["start"]-s["start_beat_seconds"]) for s in slots[1:]]
    assert all(e <= 1/FPS for e in cut_errors)
    assert all(x["end_frame"] == y["start_frame"] for x,y in zip(slots,slots[1:]))
    assert all(abs(s["start_beat_seconds"]-u) > .05 for s in slots[1:] for u in unsupported)
    assert abs(slots[-1]["end"]-duration) <= 1/FPS
    per_section = {section: [s["duration_frames"]/FPS for s in slots if s["section_proposed"]==section] for section in ("Verse","Chorus","Outro")}
    assert sum(per_section["Chorus"])/len(per_section["Chorus"]) < sum(per_section["Verse"])/len(per_section["Verse"])
    qa = {"check": "proposal only", "frame_count": slots[-1]["end_frame"], "song_duration_seconds": duration,
          "planned_video_duration_seconds": slots[-1]["end"], "duration_difference_ms": round(abs(slots[-1]["end"]-duration)*1000,4),
          "interior_cuts": len(cut_errors), "max_cut_error_ms": round(max(cut_errors)*1000,4), "max_cut_error_frames": round(max(cut_errors)*FPS,6),
          "checker_limit_ms": 1.5/FPS*1000, "internal_limit_ms": 1000/FPS, "unsupported_positions_used": 0,
          "distinct_planned_clips": len({s["clip"] for s in slots}), "acquired_clips": 0,
          "mean_slot_seconds": {k: round(sum(v)/len(v),4) for k,v in per_section.items()},
          "vocal_alignment_verified": False, "status": "PASS numerical proposal checks; media, actual sung timing and approval pending"}
    timeline = {"fps": FPS, "size": "1920x1080", "song": "song.mp3", "proposal_only": True, "approval_status": "pending",
                "video_codec": "h264", "audio_codec": "aac", "song_duration_seconds": duration, "frame_count": slots[-1]["end_frame"],
                "title": {"english": "JUST ONE MORE PROMPT", "hebrew": "לבנת וליאת נגד הטוקנים", "entrance_start_frame": frame(.718), "hold_start_frame": frame(1.212), "exit_start_frame": frame(5.172), "exit_end_frame": frame(5.68), "entrance_beat": .718, "duration_neutral": True},
                "transition": {"at_scene": "S06", "name": "amber_flash_to_navy", "visible_frames": 6, "center_frame": slots[5]["start_frame"], "method": "frame-local tint/wipe over existing frames; no overlap, no added frames"},
                "token_meter": {"fictional": True,"blocks":5,"safe_area":"upper right, outside subtitle band",
                                "keyframes":[{"frame":0,"level":5},{"frame":slots[4]["start_frame"],"level":4},
                                             {"frame":slots[7]["start_frame"],"level":3},{"frame":slots[9]["start_frame"],"level":2},
                                             {"frame":slots[11]["start_frame"],"level":1},{"frame":slots[14]["start_frame"],"level":0},
                                             {"frame":slots[15]["start_frame"],"level":1}]},
                "subtitles": {"file":"lyrics.srt","status":"pending actual sung timings; do not create estimated SRT","direction":"RTL","font":"Noto Sans Hebrew or verified Arial fallback","safe_area":"bottom 12 percent, away from faces and meter"},
                "render_policy": {"editing_clock":"absolute frame positions", "base_clip_replacement":"edit slot.clip and clip_in only for ordinary shots; split panel paths are independently replaceable", "audio":"map song once; mute every visual track", "render_status":"not implemented in Phase 3"},
                "slots": slots, "validation": qa}
    shotlist = {"status":"PROPOSED — no acquisition or final scene production authorized", "approval_status":"pending", "human_gate":"Approve shot list, characters, source plan and timing review before acquisition", "shots": shots}
    for name, payload in [("timeline-proposal.json", timeline),("shotlist.json",shotlist),("artifacts/phase3-planning/timeline-validation.json",qa)]:
        path = ROOT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2)+"\n",encoding="utf-8")
    lines = ["# Proposed storyboard — approval required", "", "The lyric associations and Verse/Chorus/Outro ranges are **untimed planning hypotheses**, not measured singing timestamps. Every interior visual cut is mapped to a supported beat using absolute nearest-frame conversion (30 fps). End frames are exclusive. The final frame boundary is derived from the song duration. No media has been acquired.", "", "| Scene | Time / frames | Beat indices (1-based) | Lyric / section proposed | Visual and camera | Characters / expression | Purpose and animation | Overlay / transition | Source and rights | Confidence |", "|---|---|---|---|---|---|---|---|---|---|"]
    for s in shots:
        bi = f"{s['start_beat_index'] or 'start'} → {s['end_beat_index'] or 'end'}"
        src = s['clip_id'] + (f" + {s['optional_stock_insert_id']} optional screen inset" if s['optional_stock_insert_id'] else "")
        lines.append(f"| {s['scene_id']} {s['title']} | {s['start']:.3f}–{s['end']:.3f}s ({s['duration_seconds']:.3f}s); {s['start_frame']}–{s['end_frame']} | {bi} | L{s['lyric_line']} / {s['section_proposed']}: {s['lyric_text']} | {s['visual']} {s['camera']} | {s['characters']}; {s['expression']} | {s['emotional_purpose']}; {s['animation']} | {s['overlay']}; {s['transition']} | {src}; pending rights/approval; requires {s['required_source_duration_seconds']:.3f}s | beat aligned; lyrics unverified |")
    lines += ["", "## Numerical proposal QA", "", f"{qa['interior_cuts']} interior cuts; max error {qa['max_cut_error_ms']:.4f} ms ({qa['max_cut_error_frames']:.6f} frames); {qa['frame_count']} frames; duration difference {qa['duration_difference_ms']:.4f} ms. All proposed cuts use the supported grid and no flagged unsupported positions. Average Verse slot {qa['mean_slot_seconds']['Verse']:.3f}s versus Chorus {qa['mean_slot_seconds']['Chorus']:.3f}s. Timing acceleration is conditional on confirming the sung chorus. See `timeline-proposal.json` and `shotlist.json` for exact values.", "", "No production clips, source approvals or rendered video exist. The eight optional stock inserts are documented separately; they count only if actually used and qualifying. The original 16 planned animation clips need rights/provenance and lecturer category confirmation."]
    (ROOT / "storyboard.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(json.dumps(qa,indent=2))


if __name__ == "__main__":
    main()
