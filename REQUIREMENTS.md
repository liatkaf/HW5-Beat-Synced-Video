# Requirements traceability
Sources: lecturer slides practice stages (S1–S13), theory, unchanged check_project.py; project additions labeled.

| ID | Source | Requirement | Implementation/evidence | Validation | Status |
|---|---|---|---|---|---|
| 1 | S1 | Git, environment READY, agent | checker / screenshot | exit 0 | READY rerun, screenshot and versions captured |
| 2 | S2 | Brief topic/emotion/audience/type/length/leading track/desired feeling | brief.md | human approval | Pending |
| 3 | S3 | 8–12 lyric lines ≤7 words, Verse/Chorus/Outro | embedded USLT lyrics / music-experiment.md | count lines/words | Both candidates pass written text (10 lines, maximum 7; 3 section tags); sung words pending review |
| 4 | S3 | Student manually edits ≥1 line, explain why, read aloud | original/revised lyrics | diff + student confirmation | Embedded P spelling difference observed; human edit attribution and rationale unverified |
| 5 | S4 | Original 30–60 s song, clear drum; Hebrew project choice | music-experiment.md; local candidates | decoded duration and listening | Both durations pass; measured beat evidence; source originality student-stated and Suno tags corroborate; final listening/selection pending |
| 6 | S4 | Five style elements, requested BPM | style.md | emotion genre instruments voice BPM | Requested BPM documented; exact style prompt and audible assessment pending |
| 7 | S4 | ≥2 versions one controlled variable; download selected only | music-experiment.md | compare prompts and decision | Two versions local for experiment (deviation from selected-only download); intended tempo variable student-stated; spelling difference and exact prompt evidence need clarification; final selection pending |
| 8 | S5 | Actual BPM 60–200, beat timestamps, one-line summary | beats.json / script | audio analysis and checker | Both candidates measured (107.9581/119.0876 BPM); final approved beat grid pending |
| 9 | S5 | Waveform, intro coverage, click audition, half/double tempo | artifacts/beats.png / corrections | ear check | Both candidate waveforms, intro and click sample checks complete; unsupported gaps and human listening pending |
| 10 | S6 | Shot list per section, type, English search, calculate count, vary neighbors | shotlist.json | human review | Pending |
| 11 | S6–7 | Human approval before acquiring; rejected proposal | approval log / README | approval timestamp | Pending |
| 12 | S7 | ≥8 distinct licensed clips, only needed seconds | clips/ and sources.csv | count and license review | Pending |
| 13 | S7 | Complete clip,url,creator,license,approved_by | sources.csv | checker and row/file equality | Pending |
| 14 | S8 | JSON timeline starter format, why, rough render and timeline image | timeline.json, rough.mp4, artifacts/timeline.png | validate and render | Pending |
| 15 | S8 | Common dimensions/fps, mute original audio | normalized clips | ffprobe | Pending |
| 16 | S8/12 | Beat cuts ≤2 frames; checker ≤1.5; gap ≤0.5 frame | cut report | absolute times and visual review | Pending |
| 17 | S8 | Faster chorus, duration within 2 frames | timeline and output | probe and pace | Pending |
| 18 | Theory cuts | Intentional match or motion cut | timeline why | visual review | Pending |
| 19 | S9 | Special transition at section change, unchanged length | JSON, render evidence | duration and downstream cuts | Pending |
| 20 | S9 | Overlay beat entry/exit, avoid faces/subtitle area | artifacts/layers.png | visual and timing check | Pending |
| 21 | S10 | Each sung line synchronized; readable Hebrew, punctuation, three SRT excerpts | lyrics.srt | listen, silent review, ≥4 cues, order/bounds | Pending |
| 22 | S11 | Title entrance ≤1 beat, hold twice readable, exit, 3 frames | title frames | visual timing | Pending |
| 23 | S12 | One-command JSON render and original check_project.py | script / checker output | run both | Pending |
| 24 | S12 | Replace one clip only through JSON, tokens/requests, before/after | diff, frames, log | same cuts and code | Pending |
| 25 | Checker | Final MP4 30–60 s, audio/video, duration diff <0.15 s, <95 MB | probe logs | apply stricter 2-frame test | Pending |
| 26 | S13 | README ten sections, no TODO, ≥3 linked images, 3 student lessons | README and artifacts | checker and reader | Structure done |
| 27 | S13 | Git code/data/report, exclude original clips/secrets and lecturer materials; public per latest student instruction | repo audit | staged list, visibility | Phases 1 and 2A published; restricted audio and lecturer materials remain local |
| 28 | Part B/S13; student clarification 2026-12-30 | Slides describe individual classroom exercise; Homework 5 paired per student; one shared LIATLVNT project and public repository; 20 s screening and hardest lesson per slides | collaboration record / shared report | student clarification recorded; screening pending; Moodle not independently inspected | Paired format confirmed by student; screening pending |
| 29 | Part B | Every prompt and outcome, token or request counts | PROMPTS.md, ai-usage.md | audit | Phase 1 complete; future logs pending |
| 30 | Project additions | 45–55 s target, split screen, fictional meter, bilingual title | PRD / diagram | creative handoff and render | Planned |
