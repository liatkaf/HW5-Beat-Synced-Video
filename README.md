# JUST ONE MORE PROMPT
## לבנת וליאת נגד הטוקנים
LIATLVNT · Liat and Livnat · Bar-Ilan University · Dr. Yoram Segal

Phases 1 and 2A completed and published. Phase 2B production handoff is complete: Liat explicitly approved Version B as the final song. Phase 3 awaits authorization. Homework 5 is a paired assignment according to Liat's clarification on 2026-12-30. One shared project, film, report and public repository for LIATLVNT. The slides describe an individual classroom exercise. Moodle submission instructions have not been independently inspected.

## 1. Concept and leading track
Humorous cinematic 3D satire about AI coursework, token limits, hallucinations, deadlines and perseverance. Original Hebrew song leads. Target 45–55 seconds; required 30–60.
## 2. Song: lyrics, style and versions
Livnat authored the original Hebrew lyrics and created Version A (108 BPM requested). Liat created Version B with Suno Reuse Prompt (120 BPM requested). Both embedded lyric sets contain ten lines, at most seven words each, with Verse, Chorus and Outro. Liat confirmed manually correcting PROMTIM to PROMPTIM before generating B, preserving the original meaning. The intended main variable was tempo; the spelling correction is a second difference. See [original lyric text](lyrics-original.txt), [final lyrics](lyrics.txt) and [section structure](artifacts/lyrics-structure.json). Exact style prompts remain unavailable. See [style notes](style.md) and [controlled experiment](music-experiment.md).
## 3. Requested versus measured BPM
Both production candidates were analyzed and Liat approved Version B. Phase 2A measured the lecturer practice WAV at 99.9999 BPM over 57.600 seconds, with 96 beats (9 in the first five seconds). The practice waveform, JSON and click-track are local under ignored work/practice-audio/. See [Phase 2A analysis and commands](docs/phase2a-audio.md) and [13-test execution log](artifacts/phase2a-test-results.txt). Version A measured 107.9581 BPM over 59.053 s with 98 supported beat timestamps; Version B measured 119.0876 BPM over 42.421 s with 80 supported timestamps. The candidate comparison recommends B technically (95.24% supported positions versus A's 92.45%). The selected local song.mp3 is an exact copy of B. [Production beat data](beats.json), [waveform](artifacts/beats.png) and [diagnostics](artifacts/beat-analysis.json) contain 80 supported beats (95.24% coverage), with unsupported positions flagged for review. No unverified beat or lyric/section timing was invented. The production click track remains local.

![Measured music experiment](artifacts/music-experiment-comparison.png)
## 4. Visual selection and credits
Pending approved shot list, lyric-to-shot table, rejected proposal and eight licensed sources.
## 5. Editing timeline
Pending starter-compatible timeline.json and timeline visualization, pace and special transition.
## 6. Layers, transitions and text
Planned split screen, fictional token meter, bilingual title, transition and Hebrew subtitles. Include layers.png, three title frames and three SRT excerpts.
## 7. Synchronization evidence
Practice checks: 1.451 ms maximum nearest-frame quantization error, 0.4308 ms maximum comparison against local waveform attacks, and 96 clicks verified at their exact sample positions. These are practice-analysis measurements. Candidate checks: both have maximum frame quantization error 16.6667 ms at 30 fps, and click sample placement was verified for 98 and 80 supported beats respectively. The approved B production analysis was rerun and all 80 clicks verified at exact sample positions; the maximum frame-to-local-attack difference is 28.4167 ms. Source recordings and click tracks remain local. Song-selection approval is recorded separately from outstanding human listening, gap review and rendered synchronization checks.
## 8. Token and prompt log
See PROMPTS.md and ai-usage.md.
## 9. Reproduction instructions
Run uv run check_env.py. READY confirmed by Liat in normal Windows PowerShell (student-provided exact output). See [verification report](docs/phase1-report.md). Authentic READY screenshot and [tool versions](artifacts/tool-versions.txt) captured in the normal terminal. See [audio analysis commands](docs/phase2a-audio.md), [candidate analysis](music-experiment.md) and [14-test handoff log](artifacts/phase2b-handoff-tests.txt). Render command pending.

![READY terminal validation](artifacts/env-ready.png) Obtain the lecturer starter kit separately; original lecturer files stay local. Phase 1 was published at commit 2c0aaff.
## 10. Lessons learned
Three student-authored sentences after production.
