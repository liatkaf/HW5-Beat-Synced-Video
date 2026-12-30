# Architecture
```mermaid
flowchart TD
 A[Approved creative input and audio] --> B[Beat detection and waveform]
 B --> C[Shot list and human approval]
 C --> D[Licensed media and normalization]
 D --> E[Timeline JSON]
 B --> E
 E --> F[FFmpeg rough render]
 F --> G[Effects and title]
 G --> H[Hebrew subtitles]
 H --> I[Final MP4]
 I --> J[Validation and evidence]
 J --> K[JSON clip replacement]
 K --> F
```
- Audio: librosa local onset/beat tracking; actual bpm and beats seconds in starter format. Check half/double tempo, first downbeat and intro; cautiously extrapolate stable grid only with onset/listening support, log corrections. Generate artifacts/beats.png and temporary click track against original.
- Media: ffprobe each source; aspect-preserving crop/pad, SAR 1, CFR 30, yuv420p, no clip audio. Reject inadequate lengths unless approved freeze/slowdown. Cache normalized sources locally.
- Timeline: preserve fps,size,song,slots with id,start,end,clip,clip_in,transition,why. Optional section, effects, title, overlays and split source fields. Validate relative approved paths, durations, IDs, no gaps or overlap. Round each absolute time to nearest frame independently, length = difference of boundaries; first frame zero, final nearest song duration. Internal cuts beat-aligned. Keep checker-compatible seconds.
- Renderer: FFmpeg argument arrays, explicit maps, original song mapped once, temp outputs then atomic replacement. One future command reads JSON; never hardcode scene timing. Frame and duration checks.
- Transition: beat-centered flash/wipe or xfade with extra source handles; preserve total and downstream cuts. Chorus shorter beat groups (e.g. 4 vs 2) determined after listening. Split screen independently crops/scales both approved sources and hstack/xstack for same frame window. Fictional token meter JSON-driven levels, overlay/drawbox, beat entry/exit, avoids faces/subtitle band. Bilingual title via textfile/drawtext or alpha layer, beat entry ≤1 beat, hold for two readings, timed exit.
- Hebrew SRT: manually mark actual sung starts/ends; UTF-8 logical RTL, directional marks only as needed, libass font shaping, Hebrew/Latin font coverage, contrast outline and safe margins, proof punctuation and mixed language. Burn-in planned.
- QA: compare actual frames to measured beats (checker ≤1.5 frames, slides ≤2 = 66.7 ms at 30 fps); gaps ≤0.5 frame; audio/video and song duration within 2 frames; 30–60 s; <95 MB. Probe resolution/CFR/codecs/streams, distinct clips and complete sources; validate subtitle order, bounds, all lines. Eye/ear review beginning/middle/end and silent subtitle viewing. Verify one-command reproducibility and clip replacement with unchanged cuts/code. Genuine artifacts only.
