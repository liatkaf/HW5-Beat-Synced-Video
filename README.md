# JUST ONE MORE PROMPT
## לבנת וליאת נגד הטוקנים
LIATLVNT · Liat and Livnat · Bar-Ilan University · Dr. Yoram Segal

Phase 7B is the latest cinematic production, following student approval of the Phase 7A native high-resolution pilot methodology. The new local film is **final-v4-cinematic.mp4**. [Production report](docs/phase7b-production-report.md) · [16-scene comparison gallery](artifacts/phase7b-validation/README.md) · [Licensing](docs/phase7b-licensing.md) · [Submission checklist](docs/phase7b-submission-checklist.md).

## Development record

| Phase | Explore the work |
|---|---|
| 1 ? Environment and design | [READY validation](docs/phase1-report.md) ? [Requirements](REQUIREMENTS.md) ? [PRD](PRD.md) ? [Architecture](diagram.md) |
| 2A ? Beat analysis | [Practice methodology and tests](docs/phase2a-audio.md) ? [Reusable Python pipeline](scripts/analyze_audio.py) |
| 2B ? Audio experiment | [A/B comparison](music-experiment.md) ? [Final supported beat data](beats.json) ? [Lyrics and section structure](artifacts/lyrics-structure.json) |
| 3 ? Creative development | [**Complete visual review gallery**](artifacts/phase3-review/README.md) ? [Portable HTML review](artifacts/phase3-review/review.html) ? [Storyboard](storyboard.md) ? [Creative decisions](docs/development-decisions.md) ? [Approval and remaining timing checks](docs/phase3-approval.md) |
| 4 · Production | [Completed first-cut report](docs/phase4-production-report.md) · [Approved original scene gallery](artifacts/phase4-scenes/README.md) · [Credits](sources.csv) · [Final timeline](timeline.json) · [Subtitles](lyrics.srt) · [33-test log](artifacts/phase4-validation/tests.txt) · [15/15 checker](artifacts/phase4-validation/check-project.txt) · [Release audit](docs/phase4-release-audit.md) |
| 5 · Historical polish | [Phase 5 production record — subsequently rejected](docs/phase5-production-report.md) · [Original red-team report](docs/phase5-red-team.md) |
| 6 · Storyboard master | [**Original-to-rendered 16-scene gallery**](artifacts/phase6-validation/README.md) · [Production report](docs/phase6-production-report.md) · [Timeline](timeline-storyboard.json) · [Actual validation](artifacts/phase6-validation/verification.json) · [Licensing status](docs/phase6-licensing.md) |
| 7A/7B · Cinematic production | [**16-scene gallery**](artifacts/phase7b-validation/README.md) · [Native assets](artifacts/phase7b-scenes/README.md) · [Cinematic timeline](timeline-cinematic.json) · [Production report](docs/phase7b-production-report.md) |
| Collaboration and development practice | [Student contributions](COLLABORATION.md) ? [Task tracker](TASKS.md) ? [Prompt archive](PROMPTS.md) ? [AI usage](ai-usage.md) ? [Permanent publication policy](docs/publication-policy.md) ? [Verified Phase 3 release audit](docs/phase3-release-audit.md) |

![Approved Liat and Livnat character reference sheet](artifacts/phase3-review/character-reference.png)

[![Original storyboard contact sheet](artifacts/phase3-review/storyboard-contact-sheet.png)](artifacts/phase3-review/README.md)

## 1. Concept and leading track
Humorous cinematic 3D satire about AI coursework, token limits, hallucinations, deadlines and perseverance. Original Hebrew song leads. Target 45–55 seconds; required 30–60.
## 2. Song: lyrics, style and versions
Livnat authored the original Hebrew lyrics and created Version A (108 BPM requested). Liat created Version B with Suno Reuse Prompt (120 BPM requested). Both embedded lyric sets contain ten lines, at most seven words each, with Verse, Chorus and Outro. Liat confirmed manually correcting PROMTIM to PROMPTIM before generating B, preserving the original meaning. The intended main variable was tempo; the spelling correction is a second difference. See [original lyric text](lyrics-original.txt), [final lyrics](lyrics.txt) and [section structure](artifacts/lyrics-structure.json). Exact style prompts remain unavailable. See [style notes](style.md) and [controlled experiment](music-experiment.md).
## 3. Requested versus measured BPM
Both production candidates were analyzed and Liat approved Version B. Phase 2A measured the lecturer practice WAV at 99.9999 BPM over 57.600 seconds, with 96 beats (9 in the first five seconds). The practice waveform, JSON and click-track are local under ignored work/practice-audio/. See [Phase 2A analysis and commands](docs/phase2a-audio.md) and [13-test execution log](artifacts/phase2a-test-results.txt). Version A measured 107.9581 BPM over 59.053 s with 98 supported beat timestamps; Version B measured 119.0876 BPM over 42.421 s with 80 supported timestamps. The candidate comparison recommends B technically (95.24% supported positions versus A's 92.45%). The selected local song.mp3 is an exact copy of B. [Production beat data](beats.json), [waveform](artifacts/beats.png) and [diagnostics](artifacts/beat-analysis.json) contain 80 supported beats (95.24% coverage), with unsupported positions flagged for review. No unverified beat or lyric/section timing was invented. The production click track remains local.

![Measured music experiment](artifacts/music-experiment-comparison.png)

![Measured production waveform and supported beats](artifacts/beats.png)
## 4. Visual selection and credits
[Storyboard](storyboard.md), [shot list](shotlist.json), [character design](character-design.md), and [visual direction](visual-direction.md) guided sixteen completed original production scenes. All eight approved Pexels sources were acquired, fully decoded, credited, and integrated into prominent fictional display windows. See [actual source evidence](artifacts/phase4-validation/acquired-sources.json) and [credits](sources.csv). Lecturer confirmation of composite clip qualification remains due.
## 5. Editing timeline
[Final timeline](timeline.json) contains 1,273 frames at 30 FPS with 15 interior supported-beat cuts, 0.5-frame maximum deviation and zero gaps. The human-reviewed average verse shot is 3.240 s and chorus 1.863 s. The earlier [rough timeline](timeline-rough.json) is preserved. The 42.433 s local final film is 27.218 MB.
![Actual verified production timeline](artifacts/phase4-validation/timeline.png)

## 6. Layers, transitions and text
The film includes split screens, a five-block token meter, a corrected animated bilingual title, a six-frame duration-neutral amber-to-navy transition, moving fictional interface cards and the final Enter payoff. Ten human-reviewed Hebrew [SRT cues](lyrics.srt) were burned in using explicit RTL embedding for mixed Hebrew-English text. [Decoded frame and timing evidence](docs/phase4-production-report.md).
## 7. Synchronization evidence
Practice and candidate analyses remain documented above. Actual final full audio/video decoding verifies 1,273 constant-rate frames, 15/15 supported interior beat cuts, 0.5-frame maximum deviation, 33.333 ms audio/video difference, and the approved audio waveform correlation of 0.99919056 at zero lag. [Strict validation](artifacts/phase4-validation/final-verification.json) and [original checker](artifacts/phase4-validation/check-project.txt) passed. Liat’s [completed playback review](artifacts/phase4-validation/lyric-timing-reviewed.json) confirms all ten cues and click-track review.
## 8. Token and prompt log
See PROMPTS.md and ai-usage.md.
## 9. Reproduction instructions
Run `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\complete-phase4.ps1 -NoOpen` in the complete authorized local project. FFmpeg and Python runtime accessibility were restored with project-local tools; original environment READY and the 30-frame smoke test passed. [Reproduction details](docs/phase4-production-report.md) and the [original Phase 1 report](docs/phase1-report.md). The earlier audio analyses remain reproducible from the authorized audio files.

![READY terminal validation](artifacts/env-ready.png) Obtain the lecturer starter kit separately; original lecturer files stay local. Phase 1 was published at commit 2c0aaff.
## 10. Lessons learned
[Development decisions](docs/development-decisions.md) preserve observed lessons. Phase 4 demonstrated the importance of checking actual mixed-language rendered text, preserving reviewed SRT text while applying RTL display controls, and separating simultaneous moving cards. The students’ final personal reflection sentences and screening remain due.

## Phase 5 · Creative polish and submission readiness

The separate local `final-v2.mp4` preserves the Phase 4 baseline and the approved song. Explore [Phase 5 production report](docs/phase5-production-report.md), [creative improvements](docs/phase5-creative-improvement.md), [corrected Hebrew display transcript](lyrics-display.txt), [subtitle timing](lyrics-v2.srt), [polished timeline](timeline-v2.json), [full-film replacement experiment](docs/phase5-replacement.md), [red-team audit](docs/phase5-red-team.md), and [submission checklist](docs/phase5-submission-checklist.md). The public record contains eligible evidence; the two completed movies and original recordings remain in the authorized local project.

## Phase 6 · Storyboard-driven rebuild

The student rejected the Phase 5 visual approach and required the original approved sixteen-panel artwork as the visual source. The separate local `final-v3-storyboard.mp4` directly animates all sixteen original compositions. [Production report](docs/phase6-production-report.md) · [**16-scene original-to-rendered visual gallery**](artifacts/phase6-validation/README.md) · [Storyboard timeline](timeline-storyboard.json) · [Actual validation](artifacts/phase6-validation/verification.json) · [Master licensing assessment](docs/phase6-licensing.md). The original reviewed Hebrew subtitle file [lyrics-v2.srt](lyrics-v2.srt) and the Version B song remain unchanged. The master contains one genuinely visible licensed screen texture; all eight original sources remain preserved and credited, and the eight-used-clips academic condition remains unresolved.

![Animated storyboard detail comparison](artifacts/phase6-validation/animated-detail-comparison.png)

## Phase 7B · actual cinematic quality and validation

The new local final-v4-cinematic.mp4 is 1920 × 1080, 30 FPS, 1,273 decoded frames, 42.433333 seconds and 27.41 MB. All 15 original scene cuts remain within 0.5 frame of measured supported beats; A/V difference 33.333 ms. The lecturer checker passed 15/15 and all 33 automated tests passed. Chrome playback was verified. Eight distinct licensed footage excerpts are genuinely visible, with lecturer acceptance of screen composites pending. [Measured results](artifacts/phase7b-validation/verification.json) · [Full-film JSON replacement](docs/phase7b-replacement.md) · [Final audit](docs/phase7b-red-team.md).

![Cinematic final golden token payoff](artifacts/phase7b-validation/S16.png)

Latest render command: \`powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\render-cinematic.ps1 -Timeline timeline-cinematic.json -Output final-v4-cinematic.mp4\`.

[Verified public release audit](docs/phase7b-release-audit.md).
