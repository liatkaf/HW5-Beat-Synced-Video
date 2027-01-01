# Phase 6 · Storyboard-driven visual rebuild

The student explicitly rejected `final-v2.mp4` because it did not remain sufficiently faithful to the approved Phase 3 storyboard. The Phase 4 and Phase 5 films and reports remain historical records. The new requested local file is `final-v3-storyboard.mp4`, SHA-256 `7b5e73757249030c4c0e379e3d3a047fe9b8cf9ae6ee630e6ccc2629d04cb803`.

## Direct original-art production

Every one of the 16 base images comes directly from its corresponding individually approved Phase 3 panel. The original 1672×941 contact sheet is the highest-resolution source located; individual stored panels are 418×235 or 418×236. The uniform crops are pixel-identical to the corresponding sheet cells but omit some nonuniform panel edges. The renderer recovers those original edge pixels from the approved sheet, crops the exact panel interior and repairs only the small numbered beige badge via deterministic inpainting. It then performs high-quality non-generative scaling and restrained camera motion. The source is low resolution and detail cannot be recovered beyond its native pixels; no unrelated replacement artwork or AI redraw was used.

The actual [16-scene original-to-rendered gallery](../artifacts/phase6-validation/README.md) records each approved panel, decoded midpoint, implemented animation and remaining difference. The original objects, expressions, split lines, wall clock, purple document icons, success ribbon, coffee cup, red warning, frozen cursor, countdown and golden token are visible. A separate caption band preserves all important image elements. Existing artwork pixels are animated through localized warps, masks, light pulses, original paper pile growth, progress-bar animation, red seconds glyph replacement and token glow. This is 2.5D still-art animation with one moving licensed screen texture, without full character rigs, facial performance, lip synchronization or simulated depth. The original yellow bird has a comb in the artwork; it is retained exactly as approved instead of being reimagined as a different duck.

The first animation preview showed ghosting in loading bars and misaligned countdown digits. The code was corrected, and the entire corrected master plus the full alternative were independently rebuilt. The previous Phase 6 candidate is preserved locally. Actual [animated detail comparison](../artifacts/phase6-validation/animated-detail-comparison.png), [motion-frame hashes](../artifacts/phase6-validation/motion-frame-hashes.json), [title-hold frame](../artifacts/phase6-validation/title-hold.png) and [restoration provenance](../artifacts/phase6-validation/panel-restoration.json) document the actual output. The original frames and source files remain byte-identical to their prior recorded manifests in the [preservation audit](../artifacts/phase6-validation/preserved-inputs.json).

## Technical validation

| Check | Actual result |
|---|---|
| Final video | 13,904,447 bytes, H.264 MP4, 1920×1080 CFR 30 FPS |
| Frame count | 1,273 decoded frames |
| Video/audio duration | 42.433333 s / 42.400000 s |
| A/V difference | 33.333 ms, within two frames |
| Beat cuts | 15 interior cuts, max 0.5 frame, prior reviewed cut boundaries unchanged |
| Audio | Approved Version B input SHA-256 unchanged; 2,035,200 decoded samples; correlation 0.99919056 |
| Subtitles | Ten exact approved Hebrew text cues, all ten rendered bands visually checked; previously confirmed timings unchanged |
| Full video/audio decode | Passed for both corrected master and full-film alternative |
| Environment | READY |
| Regression tests | 33/33 passed |
| Unchanged lecturer checker | 15/15 passed on isolated copy of master under expected filenames |
| Chrome playback | Passed, advanced playhead, 1920×1080, 42.433333 s |
| Licensed stock | 1 used / 8 retained and credited; condition unresolved |

See [actual numerical verification](../artifacts/phase6-validation/verification.json), [tests](../artifacts/phase6-validation/tests.txt), [unchanged checker](../artifacts/phase6-validation/checker.txt), [Chrome result](../artifacts/phase6-validation/browser-playback.txt), [licensing assessment](phase6-licensing.md) and [master-only credits](../sources-storyboard.csv). The unchanged lecturer checker passes but does not prove actual visible licensed-video count. The eight-source condition is explicitly unresolved. The previous audio and both older films retain their known SHA-256 values. No files on the original C project were changed; rendering, package storage and review caches use D.

## One-command rendering and replacement

Restore the original approved artwork and authorized local song/source file, ensure the D-drive Phase 4 Python/FFmpeg tools exist, and install Pillow 13.0.0 / OpenCV headless 5.1.0.95 into the ignored `work/tools/phase6-packages` with NumPy already in the project-local tools. The PowerShell wrapper was syntax-validated. The actual corrected renderer invocation used the existing D-drive tool configuration and `Invoke-LiatlvntPython scripts/render_phase6.py --timeline timeline-storyboard.json --output work/final-v3-storyboard-corrected.mp4`; the corrected candidate was promoted to the requested name after preserving the preliminary output. The production can be rebuilt in a single command to a new filename:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\render-phase6.ps1 -Timeline timeline-storyboard.json -Output work/rebuilt-storyboard.mp4
```

The [isolated alternative](../artifacts/phase6-validation/timeline-alternative.json) changes only `slots[2].clip` from panel 03 to panel 08. It was fully rendered with the same corrected code and command form, with no other timeline fields or timing changes. Actual corrected render time 286.710 s; alternative 286.436 s. The preliminary candidate took 333.164 s and remains locally preserved. All 15 untouched normalized shots are byte-identical and only slot 3 differs, as the [actual shot hashes](../artifacts/phase6-validation/replacement-slot-hashes.json) prove. The alternative uses a single changed approved storyboard base image reference, not a newly acquired licensed video. [Before](../artifacts/phase6-validation/replacement-before.png) and [after](../artifacts/phase6-validation/replacement-after.png) are actual decoded alternative comparison frames.

## Handoff

Open the local `work/phase6-review.html` in Chrome to view the storyboard master, all 16 side-by-side original and rendered comparisons, animated detail and Hebrew subtitle evidence, source limitations, actual validations and alternate comparison. The original Phase 4/5 outputs are preserved and linked in the local review. The complete movie, audio, raw sources, and local-only media remain private. No Moodle submission has been made. The students' final screening and lecturer confirmation of the licensed-clip requirement remain pending.

## Verified public release

The [Phase 6 storyboard production commit a952c3a](https://github.com/liatkaf/HW5-Beat-Synced-Video/commit/a952c3a3d8bafa23525fc54e9dd772589749566d) was pushed as a fast-forward from the Phase 5 audit commit. The exact 51 staged files passed the content audit: 193 repository-relative links, 23 PNG CRC and metadata checks, and no restricted paths or private credential patterns. Authenticated GitHub identity liatkaf and PUBLIC visibility were verified. Independent anonymous repository access returned HTTP 200, and all 16 rendered comparison images plus 11 key artifacts were retrieved with exact committed Git blob SHA matches. The [actual anonymous verification record](../artifacts/phase6-validation/public-verification.json) records all 27 matches. Livnat’s independent greenlivnat-patch-1 branch remained at `09d869980fc87bf6a06438191c8b444d4edd3afa`. No full film or audio was published.
