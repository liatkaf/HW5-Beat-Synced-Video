# Requirements traceability
Sources: lecturer slides practice stages (S1–S13), theory, unchanged check_project.py; project additions labeled.

| ID | Source | Requirement | Implementation/evidence | Validation | Status |
|---|---|---|---|---|---|
| 1 | S1 | Git, environment READY, agent | checker / screenshot | exit 0 | READY rerun, screenshot and versions captured |
| 2 | S2 | Brief topic/emotion/audience/type/length/leading track/desired feeling | brief.md | human approval | Creative brief and storyboard approved by Liat |
| 3 | S3 | 8–12 lyric lines ≤7 words, Verse/Chorus/Outro | embedded USLT lyrics / music-experiment.md | count lines/words | Approved 10-line B text and actual ten human-confirmed cue boundaries |
| 4 | S3 | Student manually edits ≥1 line, explain why, read aloud | original/revised lyrics | diff + student confirmation | Liat explicitly confirmed manually correcting PROMTIM to PROMPTIM before B, preserving meaning; source text diff verified. Read-aloud/listening not reported |
| 5 | S4 | Original 30–60 s song, clear drum; Hebrew project choice | music-experiment.md; local candidates | decoded duration and listening | B approved and supplied; click-track and lyric playback review confirmed by Liat |
| 6 | S4 | Five style elements, requested BPM | style.md | emotion genre instruments voice BPM | Requested BPM documented; exact style prompt and audible assessment pending |
| 7 | S4 | ≥2 versions one controlled variable; download selected only | music-experiment.md | compare prompts and decision | Two versions local (selected-only download deviation); intended main variable requested BPM 108 to 120, plus Liat-confirmed spelling correction. Strict single-variable criterion is not met; exact style prompts unavailable; B approved |
| 8 | S5 | Actual BPM 60–200, beat timestamps, one-line summary | beats.json / script | audio analysis and checker | Selected B 119.0876 BPM, 80 supported timestamps; unsupported positions omitted |
| 9 | S5 | Waveform, intro coverage, click audition, half/double tempo | artifacts/beats.png / corrections | ear check | 80 click samples verified; Liat confirmed click-track playback review |
| 10 | S6 | Shot list per section, type, English search, calculate count, vary neighbors | shotlist.json | human review | 16 approved planned shots implemented; line associations retimed from actual review |
| 11 | S6–7 | Human approval before acquiring; rejected proposal | docs/phase3-approval.md / media-candidates.md | approval timestamp | All eight revised pages explicitly approved by Liat before acquisition |
| 12 | S7 | ≥8 distinct licensed clips, only needed seconds | clips/ and sources.csv | count and license review | 8 distinct approved moving footage files fully decoded and integrated; lecturer composite qualification remains unconfirmed |
| 13 | S7 | Complete clip,url,creator,license,approved_by | sources.csv | checker and row/file equality | 8/8 actual credit rows complete; file hashes and source metadata recorded |
| 14 | S8 | JSON timeline starter format, why, rough render and timeline image | timeline-proposal.json; later timeline.json, rough.mp4, artifacts/timeline.png | validate and render | Actual rough and final timeline JSON, timeline visualization, both playable local cuts produced |
| 15 | S8 | Common dimensions/fps, mute original audio | normalized clips | ffprobe | Final 1920×1080 CFR 30, 1273 decoded frames, one AAC audio track, approved-song waveform correlation 0.99919056 |
| 16 | S8/12 | Beat cuts ≤2 frames; checker ≤1.5; gap ≤0.5 frame | proposal QA / final cut report | absolute times and visual review | 15/15 beat cuts, maximum 0.5 frame, zero timeline gaps |
| 17 | S8 | Faster chorus, duration within 2 frames | proposal and output | probe and pace | Actual reviewed pace verse 3.240 s vs chorus 1.863 s; A/V difference 33.333 ms, within two frames |
| 18 | Theory cuts | Intentional match or motion cut | visual-direction.md | visual review | Camera geometry and split-screen composition implemented; final shot-by-shot screening pending |
| 19 | S9 | Special transition at section change, unchanged length | timeline-proposal.json, later render evidence | duration and downstream cuts | Six-frame frame-local amber-to-navy transition at frame 486, full frame count unchanged |
| 20 | S9 | Overlay beat entry/exit, avoid faces/subtitle area | visual-direction.md / later layers.png | visual and timing check | Five-block display, moving UI cards and split screens rendered; simultaneous cards staggered after actual frame review |
| 21 | S10 | Each sung line synchronized; readable Hebrew, punctuation, three SRT excerpts | lyrics.srt | listen, silent review, ≥4 cues, order/bounds | 10 confirmed cue boundaries preserved; new exact all-Hebrew captions separately rendered and visually checked |
| 22 | S11 | Title entrance ≤1 beat, hold twice readable, exit, 3 frames | timeline-proposal.json / later title frames | visual timing | Corrected bilingual opening title; 14-frame entrance, 119-frame hold, 15-frame exit, decoded frames captured locally |
| 23 | S12 | One-command JSON render and original check_project.py | script / checker output | run both | Existing one-command entry point executed, rerun successful on preserved outputs; 33 tests plus 15/15 lecturer checks |
| 24 | S12 | Replace one clip only through JSON, tokens/requests, before/after | diff, frames, log | same cuts and code | Phase 5 full-film replacement passed, one source field changed; both 1,273-frame outputs verified |
| 25 | Checker | Final MP4 30–60 s, audio/video, duration diff <0.15 s, <95 MB | probe logs | apply stricter 2-frame test | Final 42.433 s, 27.218 MB; full A/V decoding passed; 33.333 ms difference |
| 26 | S13 | README ten sections, no TODO, ≥3 linked images, 3 student lessons | README and artifacts | checker and reader | README ten sections and images checked; 15/15 lecturer checker; student personal reflection pending |
| 27 | S13 | Git code/data/report, exclude original clips/secrets and lecturer materials; public per latest student instruction | repo audit | staged list, visibility | Phases 1–3 published; eligible Phase 4 files published at ffbe27a and anonymously verified; restricted media stays local |
| 28 | Part B/S13; student clarification 2026-12-30 | Slides describe individual classroom exercise; Homework 5 paired per student; one shared LIATLVNT project and public repository; 20 s screening and hardest lesson per slides | collaboration record / shared report | student clarification recorded; screening pending; Moodle not independently inspected | Paired format confirmed by student; screening pending |
| 29 | Part B | Every prompt and outcome, token or request counts | PROMPTS.md, ai-usage.md | audit | Phase 1 complete; future logs pending |
| 30 | Project additions | 45–55 s target, split screen, fictional meter, bilingual title | PRD / diagram | creative handoff and render | Planned |

Phase 4 superseding evidence: [actual production report](docs/phase4-production-report.md), [verification](artifacts/phase4-validation/final-verification.json), [reviewed lyrics](artifacts/phase4-validation/lyric-timing-reviewed.json), and [checker](artifacts/phase4-validation/check-project.txt).

## Phase 5 independent requirement classifications

[Final Red Team audit](docs/phase5-red-team.md) classifies all 30 requirements with genuine evidence and residual limitations.

## Phase 6 superseding assessment

The student rejected the Phase 5 visuals. The current storyboard master fulfills the 16 original scene concepts, source-audio and timecode integrity, 1920×1080 CFR/frame count, title, transition, faster chorus, exact Hebrew subtitle and whole-film JSON-only replacement tests. The unchanged original checker reports 15/15 and regression suite 33/33. The eight-source footage condition is **PARTIAL / not met by this master:** eight files and complete original credits are retained, only one actual compatible licensed source is used for 1.5 s in S12. The checker does not validate actual source visibility. Full character animation remains unavailable; source pixels are faithfully moved. [Actual evidence](artifacts/phase6-validation/verification.json), [licensed footage assessment](docs/phase6-licensing.md), [16-scene audit](artifacts/phase6-validation/README.md).

## Phase 7B cinematic assessment
[Production report](docs/phase7b-production-report.md) and [licensing](docs/phase7b-licensing.md) supersede Phase 6. Eight approved footage references are selected for actual cinematic integration; lecturer confirmation of composite qualification and source trimming remains pending.

Phase 7B actual checker 15/15, tests 33/33, environment READY, both complete movies 1,273 frames, A/V difference 33.333 ms; eight distinct source uses inspected. [Independent 30-requirement audit](docs/phase7b-red-team.md).

Final handoff: the cinematic louder submission film is student-approved. [Definitive independent 30-requirement audit](docs/final-red-team.md) and [final validation](docs/final-validation-report.md) supersede earlier assessment.

Academic evidence completion: [36-row final requirements traceability](docs/final-requirements-traceability.md) supersedes earlier classifications. Eight exact-length local source excerpts and 16 beat-aligned source entry/exit points verified. Historical full acquisition and composite acceptance remain distinct. Original A prompt and Livnat’s manual revisions recovered.
