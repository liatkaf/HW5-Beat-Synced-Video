"""Acquire only explicitly student-approved Pexels video downloads, verify and credit them."""
from __future__ import annotations

import csv
import hashlib
import json
import shutil
import subprocess
import tempfile
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["clip", "url", "creator", "license", "approved_by"]


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            h.update(chunk)
    return h.hexdigest()


def inspect_video(path: Path, minimum: float) -> dict:
    result = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)],
                            check=True, capture_output=True, text=True, encoding="utf-8")
    data = json.loads(result.stdout)
    streams = [s for s in data["streams"] if s["codec_type"] == "video" and not s.get("disposition", {}).get("attached_pic", 0)]
    if len(streams) != 1 or "mp4" not in data["format"]["format_name"].split(","):
        raise ValueError(f"Expected one moving video stream in an MP4 container: {path.name}")
    video = streams[0]
    duration = float(video.get("duration") or data["format"]["duration"])
    if duration < minimum or min(video["width"], video["height"]) < 360 or not video.get("avg_frame_rate") or video["avg_frame_rate"] == "0/0":
        raise ValueError(f"Source geometry/duration insufficient: {path.name}")
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-nostdin", "-i", str(path),
                    "-map", "0:v:0", "-an", "-f", "null", "-"], check=True)
    if int(video.get("nb_frames") or 2) < 2:
        raise ValueError(f"Source does not contain moving frames: {path.name}")
    return {"format": data["format"]["format_name"], "duration_seconds": duration,
            "width": video["width"], "height": video["height"], "source_fps": video["avg_frame_rate"],
            "video_codec": video["codec_name"], "audio_streams": sum(s["codec_type"] == "audio" for s in data["streams"]),
            "sha256": digest(path), "bytes": path.stat().st_size, "full_decode_verified": True}


def download(item: dict, temporary: Path) -> str:
    endpoint = f"https://www.pexels.com/download/video/{item['video_id']}/"
    if item["download_url"] != endpoint:
        raise ValueError("Unexpected authorized download endpoint.")
    request = urllib.request.Request(endpoint, headers={"User-Agent": "Mozilla/5.0", "Referer": item["url"],
                                                        "Accept": "video/mp4,application/octet-stream,*/*"})
    with urllib.request.urlopen(request, timeout=60) as response:
        url = response.geturl()
        parsed = urlparse(url)
        if parsed.scheme != "https" or not (parsed.hostname == "pexels.com" or (parsed.hostname or "").endswith(".pexels.com")):
            raise ValueError("Unexpected redirect destination; inspect official source page.")
        mime = response.headers.get_content_type()
        if mime not in ("video/mp4", "application/octet-stream", "video/quicktime"):
            raise ValueError(f"Expected actual video, got {mime}. Open the authorized source page if site requires interaction.")
        expected = response.headers.get("Content-Length")
        with temporary.open("xb") as output:
            shutil.copyfileobj(response, output, length=1024 * 1024)
        if expected and temporary.stat().st_size != int(expected):
            raise ValueError("Download byte count mismatch.")
    return url


def write_records(records: list[dict]) -> None:
    path = ROOT / "sources.csv"
    staging = ROOT / "work/phase4-source-credits.tmp"
    with staging.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        for record in records:
            writer.writerow({key: record[key] for key in FIELDS})
    staging.replace(path)


def main() -> None:
    approved = json.loads((ROOT / "work/phase4-approved-sources.json").read_text(encoding="utf-8-sig"))
    if approved.get("approved_by") != "Liat" or not approved.get("eight_sources_approved"):
        raise ValueError("Explicit source approval required.")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise FileNotFoundError("Resolve the installed FFmpeg and FFprobe first.")
    items = approved["sources"]
    if len(items) != 8 or len({i["video_id"] for i in items}) != 8:
        raise ValueError("Eight approved distinct source IDs required.")
    records_path = ROOT / "work/phase4-acquired-source-evidence.json"
    records = json.loads(records_path.read_text(encoding="utf-8-sig")) if records_path.exists() else []
    expected = {f"clips/{i['clip_id']}.mp4" for i in items}
    actual = {p.relative_to(ROOT).as_posix() for p in (ROOT / "clips").iterdir() if p.is_file() and p.name != ".gitkeep"}
    if not actual <= expected:
        raise ValueError("Unrelated existing clips found; preserve and inspect them before acquisition.")
    run_dir = Path(tempfile.mkdtemp(prefix="phase4-acquire-", dir=ROOT / "work"))
    failures = []
    for item in items:
        relative = f"clips/{item['clip_id']}.mp4"
        output = ROOT / relative
        if item["approval_status"] != "approved":
            raise ValueError("Unapproved source in approved manifest.")
        try:
            previous = next((r for r in records if r["clip"] == relative), None)
            if output.exists():
                if previous is None or previous["video_id"] != item["video_id"] or previous["sha256"] != digest(output):
                    raise ValueError("Existing clip lacks matching acquired provenance; preserve it for review.")
                inspect_video(output, item["planned_minimum_seconds"])
                print(f"Preserved & verified {relative}")
                continue
            temporary = run_dir / (item["clip_id"] + ".mp4")
            final_url = download(item, temporary)
            facts = inspect_video(temporary, item["planned_minimum_seconds"])
            if facts["sha256"] in {r["sha256"] for r in records}:
                raise ValueError("Duplicate footage hash.")
            record = {"clip": relative, "url": item["url"], "creator": item["creator"],
                      "license": "Pexels Free License (https://www.pexels.com/license/)",
                      "approved_by": "Liat", "video_id": item["video_id"], "scene_id": item["scene_id"],
                      "official_download_url": item["download_url"], "actual_redirect_url": final_url,
                      "approval_evidence": item["approval_evidence"], **facts}
            # Only a fully decoded source enters clips and sources.csv.
            temporary.replace(output)
            records = [r for r in records if r["clip"] != relative] + [record]
            records_path.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            write_records(records)
            print(f"Acquired {relative}: {facts['duration_seconds']:.3f}s {facts['width']}x{facts['height']} {facts['source_fps']}")
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            failures.append((item["clip_id"], str(exc)))
            print(f"Source {item['clip_id']} blocked: {exc}")
            if not records:
                # A common inaccessible network must not cause eight repeated attempts.
                break
    if records:
        write_records(records)
    if failures or len(records) != 8:
        raise RuntimeError(f"Verified {len(records)}/8 approved moving clips; blocked={failures}. No fabricated credits.")
    if {p.relative_to(ROOT).as_posix() for p in (ROOT / "clips").iterdir() if p.is_file() and p.name != ".gitkeep"} != {r["clip"] for r in records}:
        raise ValueError("Actual clip files and source rows disagree.")
    print("Eight distinct approved moving clips verified; all actual clip credits complete.")


if __name__ == "__main__":
    main()
