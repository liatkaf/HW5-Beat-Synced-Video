"""Render approved, frame-aligned HW5 timeline to a rough and complete first cut.

Run from any directory with: uv run scripts/render_video.py
The inputs must be genuine approved media, lyrics.srt and final timeline.json.
No network access, source acquisition or publication.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STILLS = {".png", ".jpg", ".jpeg", ".webp"}
FPS = 30
WIDTH, HEIGHT = 1920, 1080
SONG_HASH = "91dcc65a90a20adaefecb7453fe929384674003469700df8658060ea5c1fb656"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(*args: str, capture: bool = False) -> str:
    result = subprocess.run(args, cwd=ROOT, check=True, text=True, encoding="utf-8",
                            capture_output=capture)
    return result.stdout if capture else ""


def local_path(value: str) -> Path:
    path = (ROOT / value).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise ValueError(f"Missing or outside-project media: {value}")
    return path


def ffprobe(path: Path) -> dict:
    return json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format",
                          "-of", "json", str(path), capture=True))


def validate_timing(timeline: dict, beats: list[float], rough: bool = False) -> None:
    if rough:
        if timeline.get("proposal_only") is not True or timeline.get("approval_status") != "rough-approved":
            raise ValueError("Explicit actual-media rough timeline required.")
    elif timeline.get("proposal_only") is not False or timeline.get("approval_status") != "approved":
        raise ValueError("Final approved timeline.json required.")
    if timeline["fps"] != FPS or timeline["size"] != "1920x1080" or timeline["song"] != "song.mp3":
        raise ValueError("Timeline must use 1920x1080, 30 fps, approved song.mp3.")
    if timeline["song_duration_seconds"] != 42.421 or timeline["frame_count"] != round(timeline["song_duration_seconds"] * FPS):
        raise ValueError("Invalid duration frame count.")
    previous = 0
    if not timeline["slots"]:
        raise ValueError("Empty timeline.")
    for slot in timeline["slots"]:
        start, end = slot["start_frame"], slot["end_frame"]
        if type(start) is not int or type(end) is not int or start != previous or end <= start:
            raise ValueError(f"Non-contiguous or empty scene: {slot['id']}")
        if abs(slot["start"] - start / FPS) > 1e-6 or abs(slot["end"] - end / FPS) > 1e-6:
            raise ValueError("Seconds differ from absolute frame values.")
        if start and min(abs(start / FPS - beat) for beat in beats) > 1 / FPS:
            raise ValueError(f"Off-beat cut: {slot['id']}")
        previous = end
    if previous != timeline["frame_count"]:
        raise ValueError("Timeline end disagrees with frame count.")
    meter = timeline["token_meter"]
    if meter["blocks"] != 5 or not meter["fictional"]:
        raise ValueError("Five fictional token blocks required.")
    if [k["level"] for k in meter["keyframes"]] != [5, 4, 3, 2, 1, 0, 1]:
        raise ValueError("Incorrect token depletion/refill sequence.")
    frames = [k["frame"] for k in meter["keyframes"]]
    if frames[0] != 0 or frames != sorted(set(frames)):
        raise ValueError("Incorrect token keyframe order.")
    title = timeline["title"]
    if not 0 <= title["entrance_start_frame"] < title["hold_start_frame"] < title["exit_start_frame"] < title["exit_end_frame"] <= previous:
        raise ValueError("Invalid title animation.")
    if min(abs(title["entrance_start_frame"] / FPS - beat) for beat in beats) > 1 / FPS:
        raise ValueError("Title entrance is off beat.")
    if title["hold_start_frame"] - title["entrance_start_frame"] > math.ceil(60 / 119.0876 * FPS):
        raise ValueError("Title entrance exceeds one beat.")
    if not any(s.get("transition", "cut") != "cut" for s in timeline["slots"]):
        raise ValueError("Special transition missing.")


def media_inputs(timeline: dict) -> list[Path]:
    """Ensure each of eight credited sources is actually in the edit as moving media."""
    with (ROOT / "sources.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    required = ("clip", "url", "creator", "license", "approved_by")
    if len(rows) < 8 or any(not all(row.get(key, "").strip() for key in required) for row in rows):
        raise ValueError("At least eight fully credited and approved sources required.")
    credits = {local_path(row["clip"]) for row in rows}
    actual = {p.resolve() for p in (ROOT / "clips").iterdir() if p.is_file() and p.name != ".gitkeep"}
    if actual != credits or len(credits) != len(rows):
        raise ValueError("Every actual source clip must have exactly one complete credit record.")
    used = set()
    for slot in timeline["slots"]:
        local_path(slot["clip"])
        if slot.get("secondary_clip"):
            local_path(slot["secondary_clip"])
        for layer in slot.get("stock_layers", []):
            clip = local_path(layer["clip"])
            if clip.suffix.lower() in STILLS:
                raise ValueError("Still images cannot count as licensed video footage.")
            if clip not in credits:
                raise ValueError(f"Stock clip lacks approved credits: {clip}")
            x, y, w, h = layer["rect"]
            if any(type(v) is not int for v in (x, y, w, h)) or min(x, y) < 0 or min(w, h) <= 0 or x + w > WIDTH or y + h > HEIGHT:
                raise ValueError("Stock layer rectangle is outside the picture.")
            if w*h < WIDTH*HEIGHT*.25:
                raise ValueError("Production stock display is too small for the substantial-composition design.")
            used.add(clip)
    if used != credits or len(used) != 8 or len({digest(path) for path in used}) != 8:
        raise ValueError("Eight distinct credited footage files must actually appear.")
    return sorted(used)


def video_track(path: Path, minimum: float) -> dict:
    streams = ffprobe(path)["streams"]
    videos = [track for track in streams if track["codec_type"] == "video"]
    if not videos:
        raise ValueError(f"No readable video stream: {path}")
    if path.suffix.lower() not in STILLS:
        duration = float(videos[0].get("duration") or ffprobe(path)["format"]["duration"])
        if not math.isfinite(duration) or duration + 1 / FPS < minimum:
            raise ValueError(f"Insufficient source duration ({duration:.3f}s): {path}")
    return videos[0]


def input_args(path: Path, offset: float) -> list[str]:
    if path.suffix.lower() in STILLS:
        return ["-i", str(path)]
    return ["-ss", f"{offset:.9f}", "-i", str(path)]


def normalize(index: int, path: Path, frames: int, width: int, height: int, label: str, motion: str, half: str | None = None) -> str:
    if half not in (None,"left","right"):
        raise ValueError("Invalid split panel crop.")
    crop = "" if half is None else f"crop=iw/2:ih:{'0' if half=='left' else 'iw/2'}:0,"
    scale = f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},setsar=1"
    if path.suffix.lower() in STILLS:
        # Native-resolution source, oversampled for a smooth frame-local camera push.
        z = "1.07-0.07*on/" if motion == "pull" else "1+0.07*on/"
        return (f"[{index}:v]{crop}scale={width*2}:{height*2}:force_original_aspect_ratio=increase,"
                f"crop={width*2}:{height*2},zoompan=z='{z}{max(1,frames-1)}':"
                f"x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={frames}:s={width}x{height}:fps={FPS},"
                f"setsar=1,format=yuv420p,trim=end_frame={frames},setpts=PTS-STARTPTS[{label}]")
    return (f"[{index}:v]{crop}fps={FPS},{scale},format=yuv420p,"
            f"trim=end_frame={frames},setpts=PTS-STARTPTS[{label}]")


def render_slot(slot: dict, output: Path) -> None:
    frames = slot["end_frame"] - slot["start_frame"]
    duration = frames / FPS
    clip = local_path(slot["clip"])
    offset = float(slot.get("clip_in", 0))
    if offset < 0:
        raise ValueError("Negative clip offset")
    video_track(clip, offset + duration)
    args = input_args(clip, offset)
    filters = []
    secondary = slot.get("secondary_clip")
    motion = slot.get("motion", "push")
    if secondary:
        second = local_path(secondary)
        second_offset = float(slot.get("secondary_clip_in", 0))
        video_track(second, second_offset + duration)
        args += input_args(second, second_offset)
        filters.extend([normalize(0, clip, frames, WIDTH//2, HEIGHT, "left", motion, slot.get("primary_crop")),
                        normalize(1, second, frames, WIDTH//2, HEIGHT, "right", "pull", slot.get("secondary_crop")),
                        "[left][right]hstack=inputs=2[base]"])
        index = 2
    else:
        filters.append(normalize(0, clip, frames, WIDTH, HEIGHT, "base", motion))
        index = 1
    current = "base"
    for n, layer in enumerate(slot.get("stock_layers", [])):
        stock = local_path(layer["clip"])
        stock_offset = float(layer.get("clip_in", 0))
        video_track(stock, stock_offset + duration)
        args += input_args(stock, stock_offset)
        x, y, w, h = layer["rect"]
        filters.append(normalize(index, stock, frames, w, h, f"stock{n}", "push"))
        filters.append(f"[{current}]drawbox=x={x-8}:y={y-8}:w={w+16}:h={h+16}:color=0x20283E:t=fill,drawbox=x={x-8}:y={y-8}:w={w+16}:h={h+16}:color=0x8274B8:t=5[panel{n}]")
        filters.append(f"[panel{n}][stock{n}]overlay={x}:{y}:shortest=1[out{n}]")
        current = f"out{n}"
        index += 1
    run("ffmpeg", "-nostdin", "-v", "error", "-n", *args, "-filter_complex", ";".join(filters),
        "-map", f"[{current}]", "-an", "-frames:v", str(frames), "-c:v", "libx264",
        "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", str(output))
    verify_frames(output, frames, audio=False)


def verify_frames(path: Path, frames: int, audio: bool) -> dict:
    data = ffprobe(path)
    tracks = data["streams"]
    video = [t for t in tracks if t["codec_type"] == "video"]
    audio_tracks = [t for t in tracks if t["codec_type"] == "audio"]
    if len(video) != 1 or len(audio_tracks) != int(audio):
        raise ValueError(f"Unexpected tracks: {path}")
    track = video[0]
    if (track["width"], track["height"], track["r_frame_rate"]) != (WIDTH, HEIGHT, "30/1"):
        raise ValueError(f"Unexpected video format: {path}")
    if int(track.get("nb_frames", 0)) != frames:
        raise ValueError(f"Frame count mismatch: {path}")
    if audio and abs(float(audio_tracks[0]["duration"]) - frames / FPS) > 2 / FPS:
        raise ValueError("Audio/video ends differ by more than two frames.")
    return data


def ass_time(frame: int) -> str:
    cs = round(frame * 100 / FPS)
    seconds, cs = divmod(cs, 100)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours}:{minutes:02}:{seconds:02}.{cs:02}"


def ui_overlay_events(timeline: dict) -> list[str]:
    """Render optional original UI cards from scene-relative approved timeline data."""
    slots = {slot["scene_id"]: slot for slot in timeline["slots"]}
    events = []
    for item in timeline.get("ui_overlays", []):
        slot = slots[item["scene_id"]]
        start_fraction, end_fraction = item["start_fraction"], item["end_fraction"]
        if not 0 <= start_fraction < end_fraction <= 1:
            raise ValueError("UI card fractions must stay within the scene.")
        span = slot["end_frame"] - slot["start_frame"]
        start = slot["start_frame"] + round(span * start_fraction)
        end = slot["start_frame"] + round(span * end_fraction)
        if start >= end:
            raise ValueError("UI card has no visible frames.")
        x1, y1 = item["from_position"]
        x2, y2 = item["to_position"]
        if not all(type(v) is int for v in (x1, y1, x2, y2)):
            raise ValueError("UI positions must be integer pixels.")
        if not (0 <= x1 <= 1400 and 0 <= x2 <= 1400 and 240 <= y1 <= 880 and 240 <= y2 <= 880):
            raise ValueError("UI card outside reserved title, meter and subtitle safe areas.")
        text = item["text"]
        if not isinstance(text, str) or not text or any(c in text for c in "{}\\\r\n"):
            raise ValueError("UI text contains ASS control characters.")
        if item.get("countdown"):
            for tick in range(start,end,FPS):
                remaining = math.ceil((end-tick)/FPS)
                tick_end=min(tick+FPS,end)
                events.append(f"Dialogue: 2,{ass_time(tick)},{ass_time(tick_end)},Card,,0,0,0,,{{\\pos({x2},{y2})}}{text}  00:{remaining:02d}")
        else:
            events.append(f"Dialogue: 2,{ass_time(start)},{ass_time(end)},Card,,0,0,0,,{{\\move({x1},{y1},{x2},{y2})}}{text}")
    return events


def write_titles(timeline: dict, path: Path) -> None:
    title = timeline["title"]
    start, hold, exit_start, end = (title[k] for k in ("entrance_start_frame", "hold_start_frame", "exit_start_frame", "exit_end_frame"))
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Title,Arial,80,&H00C9DAE5,&H00FFFFFF,&H003E2820,&H8020283E,-1,0,0,0,100,100,1,0,1,4,2,7,70,70,70,1
Style: Hebrew,Arial,62,&H0062AEE4,&H00FFFFFF,&H003E2820,&H8020283E,-1,0,0,0,100,100,0,0,1,4,2,7,70,70,70,1
Style: Meter,Arial,28,&H00C9DAE5,&H00FFFFFF,&H003E2820,&H8020283E,-1,0,0,0,100,100,0,0,1,2,0,7,70,70,70,1
Style: Card,Arial,34,&H00C9DAE5,&H00FFFFFF,&H003E2820,&H9020283E,-1,0,0,0,100,100,0,0,3,8,0,7,0,0,0,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    events = []
    for style, text, y in [("Title", title["english"], 90), ("Hebrew", title["hebrew"], 185)]:
        events.extend([
            f"Dialogue: 0,{ass_time(start)},{ass_time(hold)},{style},,0,0,0,,{{\\move(-1100,{y},70,{y})}}{text}",
            f"Dialogue: 0,{ass_time(hold)},{ass_time(exit_start)},{style},,0,0,0,,{{\\pos(70,{y})}}{text}",
            f"Dialogue: 0,{ass_time(exit_start)},{ass_time(end)},{style},,0,0,0,,{{\\move(70,{y},-1100,{y})}}{text}",
        ])
    meter_start, meter_end = timeline["meter_display_frames"]
    events.append(f"Dialogue: 1,{ass_time(meter_start)},{ass_time(meter_end)},Meter,,0,0,0,,{{\\pos(1540,50)}}STORY TOKENS")
    events.extend(ui_overlay_events(timeline))
    path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")


def final_filters(timeline: dict, titles: Path, subtitles: Path | None) -> str:
    filters = []
    start, end = timeline["meter_display_frames"]
    keyframes = timeline["token_meter"]["keyframes"]
    for pos, keyframe in enumerate(keyframes):
        first = max(start, keyframe["frame"])
        last = min(end, keyframes[pos+1]["frame"] if pos+1 < len(keyframes) else end) - 1
        if first > last:
            continue
        enabled = f"enable='between(n,{first},{last})'"
        filters.append(f"drawbox=x=1515:y=38:w=350:h=115:color=0x20283E@0.9:t=fill:{enabled}")
        for block in range(5):
            color = ("0xDD6268" if keyframe["level"] <= 1 and pos < 6 else "0xE4AE62") if block < keyframe["level"] else "0x8274B8@0.4"
            filters.append(f"drawbox=x={1540+block*60}:y=92:w=48:h=28:color={color}:t=fill:{enabled}")
    center = timeline["transition"]["center_frame"]
    for index, color in enumerate(("0xE4AE62@0.12", "0xE4AE62@0.28", "0xE4AE62@0.55",
                                   "0x20283E@0.55", "0x20283E@0.28", "0x20283E@0.12")):
        filters.append(f"drawbox=x=0:y=0:w=iw:h=ih:t=fill:color={color}:enable='eq(n,{center-3+index})'")
    # Relative project paths avoid FFmpeg's Windows drive-colon escaping.
    filters.append(f"ass={titles.relative_to(ROOT).as_posix()}")
    if subtitles is not None:
        filters.append(f"subtitles={subtitles.relative_to(ROOT).as_posix()}:force_style='FontName=Arial,FontSize=24,PrimaryColour=&H00FFFFFF,OutlineColour=&H003E2820,BackColour=&H8020283E,BorderStyle=1,Outline=2,Shadow=1,Alignment=2,MarginV=25,Encoding=-1'")
    return ",".join(filters)


def write_rtl_subtitles(source: Path, destination: Path) -> None:
    """Set explicit RTL embedding for Hebrew lines, retaining logical text and timecodes."""
    lines = source.read_text(encoding="utf-8-sig").splitlines()
    destination.write_text("\n".join(
        "\u202b" + line + "\u202c" if any("\u0590" <= c <= "\u05ff" for c in line) else line
        for line in lines
    ) + "\n", encoding="utf-8")


def render_effects(timeline: dict, beats: list[float], base_audio: Path, work: Path,
                   subtitles: Path | None, rendered: Path) -> dict:
    frames = timeline["frame_count"]
    verify_frames(base_audio, frames, audio=True)
    timeline["meter_display_frames"] = [round(beats[0] * FPS), round(beats[-1] * FPS)]
    titles = work / "title.ass"
    write_titles(timeline, titles)
    if subtitles is not None:
        rtl = work / "lyrics-rtl.srt"
        write_rtl_subtitles(subtitles, rtl)
        subtitles = rtl
    run("ffmpeg", "-v", "error", "-n", "-i", str(base_audio), "-vf", final_filters(timeline, titles, subtitles),
        "-map", "0:v:0", "-map", "0:a:0", "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(rendered))
    return verify_frames(rendered, frames, audio=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--validate-only", action="store_true")
    parser.add_argument("--rough-only", action="store_true", help="Render actual-media rough without unverified lyrics.")
    args = parser.parse_args()
    timeline = json.loads((ROOT / ("timeline-rough.json" if args.rough_only else "timeline.json")).read_text(encoding="utf-8-sig"))
    beats = json.loads((ROOT / "beats.json").read_text(encoding="utf-8-sig"))["beats"]
    validate_timing(timeline, beats, rough=args.rough_only)
    if digest(local_path("song.mp3")) != SONG_HASH:
        raise ValueError("Approved song hash mismatch.")
    stock = media_inputs(timeline)
    subtitles = None if args.rough_only else local_path("lyrics.srt")
    for name in ("ffmpeg", "ffprobe"):
        if not shutil.which(name):
            raise FileNotFoundError(f"{name} is unavailable in this terminal.")
    for path in stock:
        video_track(path, 0)
        run("ffmpeg", "-v", "error", "-xerror", "-nostdin", "-i", str(path), "-map", "0:v:0", "-an", "-f", "null", "-")
    if args.validate_only:
        print("Approved inputs and eight distinct footage files passed preflight.")
        return
    rough, final = ROOT / "rough.mp4", ROOT / "final.mp4"
    destination = rough if args.rough_only else final
    if destination.exists():
        raise FileExistsError(f"Existing output preserved: {destination.name}")
    work = Path(tempfile.mkdtemp(prefix="phase4-render-", dir=ROOT / "work"))
    for slot in timeline["slots"]:
        render_slot(slot, work / f"slot-{slot['id']:02d}.mp4")
    concat = work / "concat.txt"
    concat.write_text("".join(f"file slot-{s['id']:02d}.mp4\n" for s in timeline["slots"]), encoding="utf-8")
    base = work / "base.mp4"
    run("ffmpeg", "-v", "error", "-n", "-f", "concat", "-safe", "1", "-i", str(concat), "-map", "0:v:0", "-c", "copy", str(base))
    frames = timeline["frame_count"]
    verify_frames(base, frames, audio=False)
    base_audio = work / "verified-base-audio.mp4"
    run("ffmpeg", "-v", "error", "-n", "-i", str(base), "-i", str(ROOT/"song.mp3"),
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(base_audio))
    # Render all approved motion effects in the actual-media rough; subtitles only after verified review.
    rendered = work / destination.name
    report = render_effects(timeline, beats, base_audio, work, subtitles, rendered)
    if rendered.stat().st_size >= 95_000_000 and not args.rough_only:
        raise ValueError("Final film exceeds lecturer size limit; actual intermediate retained.")
    (work / f"{destination.stem}-ffprobe.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    # Preserve verified output atomically, never replace an existing rough or final.
    if destination.exists():
        raise FileExistsError(destination)
    rendered.rename(destination)
    print(f"{destination.name} verified: {frames} frames. Evidence: {work}; {'lyric timing pending' if args.rough_only else 'verified timing imported'}")


if __name__ == "__main__":
    main()
