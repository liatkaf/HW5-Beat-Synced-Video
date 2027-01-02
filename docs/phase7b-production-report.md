# Phase 7B — cinematic music video production

The student rejected Phase 5 for insufficient fidelity to the approved storyboard and Phase 6 for soft imagery, limited animation and poor cinematic flow. The Phase 6 individual panels were only 418 × 235 pixels. Phase 7A replaced enlargement with native high-resolution individual generation from the character identity sheet and corresponding storyboard panels. The student explicitly approved that pilot methodology and high-resolution cinematic direction for Phase 7B.

The new edit preserves the approved song, exact lyric timing and the original sixteen scene bounds. All three prior full films and the pilot remain local. Eleven new main images and seven new aligned acting/clean plates were generated separately at 1672 × 941. Nine existing approved pilot images were reused byte-for-byte. Image-to-video generation was unavailable. This production uses localized bidirectional optical-flow acting, aligned clean plates, isolated object layers, depth-like localized motion, countdown and progress animation, scene-specific camera movement and screen lighting. There is no articulated 3D animation or phoneme-accurate lip sync. No paid external credits were used.

The visual story progresses from the Wednesday classroom through mounting paperwork, absurd AI results, mutual frustration, split-screen work, false success, prompt chaos, red error, token depletion, countdown and golden shared relief. The original licensed media is integrated as three motivated cutaways and five screen compositions/textures. The approved Hebrew SRT is preserved and rendered with subtle stroke and shadow, no permanent band.

- [All sixteen native image comparisons](../artifacts/phase7b-validation/README.md)
- [Native assets and prompt record](../artifacts/phase7b-scenes/README.md)
- [Timeline](../timeline-cinematic.json)
- [Licensing and source assessment](phase7b-licensing.md)
- [Phase 7A measured pilot evidence](../artifacts/phase7b-validation/pilot-verification.json)

## Reproduction

With the authorized local media and project runtime installed, run:

\`\`\`powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\render-cinematic.ps1 -Timeline timeline-cinematic.json -Output final-v4-cinematic.mp4
\`\`\`

The renderer refuses to overwrite an existing output. The same command accepts the isolated replacement timeline and a different output name. All intermediates are created on the project drive. The complete movie and approved song remain restricted local media.

## Observed creative quality

All 16 decoded representative frames were inspected, including the fully revealed stack and four-object hallucination frames, plus all ten rendered caption bands. Character colors, hair, the partial head covering, blue/green eyes, warm classroom, purple screen interface and red-to-gold dramatic arc remain recognizable. All eight actual source midpoint frames were separately inspected. The clock macro is a time-passage insert and does not itself show 15:00; the native classroom clock and Wednesday overlay do. The yellow duck-like bird has a chicken-like crest. All ten Hebrew captions display correctly with outline/shadow and no permanent band; the last caption overlaps the lower edge of the token display slightly, without hiding its icon. Original verified cue timings were reused; no new audio transcription was attempted.

Chrome playback actually advanced to 0.16 seconds at 1920 × 1080 and reported 42.433333 seconds. [Playback evidence](../artifacts/phase7b-validation/browser-playback.txt).

## Actual measured validation

The completed local master is 27,410,125 bytes, 1920 × 1080, 30/1 CFR, 1,273 decoded frames, video duration 42.433333 seconds and audio duration 42.400000 seconds. Full picture and sound decode passed. The 33.333 ms A/V difference meets the two-frame tolerance. Audio waveform correlation to the unchanged approved source is 0.9991905643. All 15 original interior scene boundaries are within 0.5 frame of supported beats; no timing gaps. The unchanged lecturer checker passed **15/15**, regression suite **33/33**, environment **READY**. [Measured verification](../artifacts/phase7b-validation/verification.json) · [Replacement experiment](phase7b-replacement.md) · [Independent audit](phase7b-red-team.md).

Lessons: preserve native generation resolution instead of enlarging panels; isolate actual object layers and acting regions for meaningful motion; test source footage visibility in decoded output and separate that from lecturer acceptance of the compositing method.
