# Phase 4 production completed · 2027-01-01

The playable local `final.mp4` is the complete first cut of JUST ONE MORE PROMPT. It uses the original approved Version B recording and all sixteen existing production scene compositions. The actual eight licensed videos are integrated into substantial fictional display windows across eight distinct shots. Liat's completed listening review provided the ten sung-line boundaries and confirmed the click-track review. The original audio and all pre-existing assets were preserved.

## Drive migration and recovery

Compared 920 files enumerated in the original project with the copied workspace. None were missing and the sole size difference was the deliberately updated `sources.csv` during source acquisition. The original A and B recordings, selected song, both original preview files, original lecturer checkers, prompt archive, and character reference matched their originals by SHA-256. All sixteen production images matched the existing scene manifest and their duplicate working copies. The first scene-only preview matched the previous recorded hash. The second preview was preserved but FFprobe found a missing MP4 `moov` atom.

At recovery, the destination drive had 887,756,365,824 bytes available and the original drive had only 16,240,640 bytes available. The existing FFmpeg 9.1 and FFprobe executables were copied to the project-local ignored `work/tools/ffmpeg` directory. The existing Python 3.11.9 runtime and NumPy 2.4.6 were copied into project-local ignored tool directories. Temporary files, caches, Python environments and intermediate media are configured under `work/`. No original project files were deleted. The unchanged environment checker returned READY and the actual 30-frame silent camera-motion smoke passed.

## Real production inputs

- [Eight approved source credits](../sources.csv) and [acquired footage evidence](../artifacts/phase4-validation/acquired-sources.json) record exact hashes, actual durations and geometry, original creators, licensed source pages and full video decode verification. All eight source files were acquired from Pexels official downloads after Liat's recorded approval.
- [Original production scene gallery](../artifacts/phase4-scenes/README.md) records the three individually approved frames plus the manifest of all sixteen local original assets. Thirteen further frames remain locally preserved pending individual production-asset publication review.
- [Liat's completed lyric review](../artifacts/phase4-validation/lyric-timing-reviewed.json) is the actual export from the listening tool, with all ten line confirmations and click-track confirmation. The [SRT](../lyrics.srt) is derived exactly from that export.
- [Final timeline](../timeline.json) contains the absolute frame cut boundaries and all stock layers. The [rough timeline](../timeline-rough.json) records the earlier actual-media rough cut. The initial final render and its timeline are preserved locally. Decoded frames revealed incorrect mixed Hebrew/Latin bidirectional ordering and overlapping UI cards. The final render uses explicit right-to-left embedding in the renderer's derived subtitle file and staggered card positions, maintaining the original reviewed SRT and exact edit timings.

## Verified final technical results

| Check | Actual result |
| --- | --- |
| Output | `final.mp4`, 27,217,918 bytes |
| Video | H.264, yuv420p, 1920×1080, constant 30 FPS |
| Decoded frames | 1,273, full video and audio decode passed |
| Video / audio duration | 42.433333 s / 42.400000 s |
| Audio/video duration difference | 33.333 ms, within two frames |
| Approved-song decoded waveform | 2,035,200 samples at 48 kHz in both source and film, zero-lag correlation 0.99919056 |
| Beat alignment | 15/15 interior cuts, max 0.5 frame (16.667 ms), zero timeline gaps |
| Average verse / chorus / outro shot | 3.240 s / 1.863 s / 4.733 s |
| Actual licensed moving sources | 8 distinct, 8 complete credit rows |
| Subtitles | 10 human-confirmed, ordered, within film duration |
| Original lecturer checker | 15/15 passed, exit 0 |
| Automated regression suite | 33 tests passed, exit 0 |
| Film SHA-256 | `7bedc5f169ce6ba494bb9c150f56f00aa6afaf888500998b57019e9dead106cc` |

The [strict verification](../artifacts/phase4-validation/final-verification.json), [FFprobe data](../artifacts/phase4-validation/ffprobe.json), [lecturer checker log](../artifacts/phase4-validation/check-project.txt) and [test log](../artifacts/phase4-validation/tests.txt) were produced by executing the tools against the actual final film and project. The FFprobe public copy has only the workstation filename redacted. The complete local evidence includes decoded title entrance, hold and exit frames, sixteen scene captures, contact sheet, transition, mixed-language subtitle corrections, and the ending. The selected rendered samples below use individually approved original scene artwork.

![Actual rendered timeline](../artifacts/phase4-validation/timeline.png)

| S03 | S08 | S16 |
| --- | --- | --- |
| ![Rendered S03](../artifacts/phase4-validation/rendered-S03.png) | ![Rendered S08](../artifacts/phase4-validation/rendered-S08.png) | ![Rendered S16](../artifacts/phase4-validation/rendered-S16.png) |

## Reproduction

From the existing full local project, run `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\complete-phase4.ps1 -NoOpen`. The script resolves project-local installed binaries or the existing system installation, uses project-relative storage, verifies acquired sources, imports the actual reviewed cues, preserves verified existing outputs, and captures genuine frame and checker evidence. For a fresh authorized local checkout, restore the complete original production assets, approved song and lecturer-provided checkers from the authorized local files. Copy the archived approval manifest and UI input from `artifacts/phase4-validation/` to `work/phase4-approved-sources.json` and `work/phase4-ui-overlay-proposal.json`; put the reviewed cue file in `work/lyric-timing-reviewed.json`. The authorized acquisition script obtains the eight approved clips from their official links. `scripts/verify_phase4_output.py --output work/phase4-final-verification.json` executes additional decode, timing and waveform validation using NumPy.

## JSON-only replacement check

The [alternative timeline](../artifacts/phase4-validation/timeline-alternative.json) changes exactly one field, `slots[2].clip`, from the original S03 scene to an existing approved video. The existing slot renderer produced 108 frames before and after, with different decoded image hashes, and verified the alternative timeline and all eight credits. The actual final film and its timeline retain their original hashes. The raw after-capture remains in the local evidence; [computed comparison](../artifacts/phase4-validation/json-replacement.json) is public-safe. This was an isolated slot test.

## Remaining qualification and release items

The lecturer's interpretation of eight stock clips embedded as substantial visual composites remains unconfirmed. Final screening and the students' own reflections and independent review are still due. The local film, raw footage, song recordings, complete local frame gallery and lecturer materials are retained in the authorized workspace. Public film distribution requires the separate release/rights review under the permanent policy. No Moodle submission has been made.

## Phase 5 continuation

The original `final.mp4` remains the verified baseline. See [creative polish report](phase5-creative-improvement.md), [subtitle correction](phase5-subtitles.md), [replacement experiment](phase5-replacement.md), [red team](phase5-red-team.md) and [submission checklist](phase5-submission-checklist.md) for the separate improved cut.

## Phase 6 continuation

The Phase 4 film remains the unchanged historical baseline. The student rejected the Phase 5 visual approach and requested direct use of the original approved storyboard. The new independent [storyboard master](phase6-production-report.md) and [16-scene fidelity gallery](../artifacts/phase6-validation/README.md) preserve all history.
