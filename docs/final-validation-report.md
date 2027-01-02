# Definitive final technical validation

Approved file: **final-v4-cinematic-louder.mp4**. Size 27,766,643 bytes. SHA-256: \`deb50e2b62920cacd42149e1c688ace6d3698ffe12897d0f95e33f1477c31c7c\`.

| Check | Actual result |
|---|---|
| Resolution and codec | 1920 × 1080 H.264 |
| Frame rate and decoded frame count | 30/1 CFR, 1,273 |
| Video duration | 42.433333 s |
| Audio duration | 42.400000 s |
| End difference | 33.333 ms, within two frames |
| Integrated loudness | −13.00 LUFS (previous −16.78) |
| True peak | −1.26 dBTP (previous −3.28) |
| Encoded video stream | SHA-256 identical to approved prior cinematic master |
| Video packet timing | All 1,273 records identical |
| Audio packet timing | All 1,989 PTS/DTS pairs identical; last packet duration metadata changed from 1024 to 512 ticks, same effective decoded audio |
| Decoded audio | 2,035,200 samples at 48 kHz mono for analysis; both versions equal |
| Alignment | Zero sample lag in ten distributed 0.5 s windows; waveform correlation 0.987275 after gain dynamics |
| Full picture and sound decode | Pass |
| Scene beat alignment | All 15 original primary cuts, 0.5-frame maximum deviation |
| Hebrew subtitles and all image content | Identical encoded video and timestamps; ten previously visually verified captions remain unchanged |
| Licensed footage | Eight distinct earlier verified visible actual sources preserved |
| Replacement experiment | Existing two full renders and 15 identical normalized slot hashes apply to unchanged picture |
| Original lecturer checker | 15/15 passed |
| Automated tests | 33/33 passed |
| Environment checker | READY |
| Local private viewing copy | Exact approved file hash, Chrome playback advanced to 0.12 s and reported 42.433333 s, 1920 × 1080 |

The encoded video SHA-256 is \`0882a6e8181edf08108c89749404cf10c47ca3ded4e4b7f30a73dab514e13bf0\`. Existing all-scene, all-caption and stock-use frame evidence remains applicable by exact video and timestamp equality. The A/V duration and decoded audio sample alignment establish unchanged effective timing. The last AAC packet duration field differs because padding is represented differently; neither stream duration nor effective decoded samples change.

The unchanged lecturer checker was run with a separate copy of the approved film under its expected final.mp4 filename, the cinematic timeline under timeline.json and reviewed lyrics-v2.srt under lyrics.srt. The rewritten README was included. All prior files and the original song were checked against hashes and preserved. No full render was performed.

[Machine-readable verification](../artifacts/final-validation/verification.json) · [Checker](../artifacts/final-validation/checker.txt) · [Tests](../artifacts/final-validation/tests.txt) · [Environment](../artifacts/final-validation/environment.txt) · [Actual Chrome playback](../artifacts/final-validation/browser-playback.txt) · [16-scene / motion evidence](../artifacts/phase7b-validation/README.md) · [Existing full-film JSON replacement](phase7b-replacement.md).

The Chrome test is local and muted for reliable automatic playback. It verifies loading and playhead advancement, while audio measurement/decode and student approval establish sound evidence. External lecturer access is not yet verified.

Academic evidence completion: all exact encoded video, timing, audio and preservation checks rerun successfully. [New verification](../artifacts/academic-excellence-validation/verification.json), [unchanged lecturer checker 15/15](../artifacts/academic-excellence-validation/checker.txt), [33/33 tests](../artifacts/academic-excellence-validation/tests.txt), [environment READY](../artifacts/academic-excellence-validation/environment.txt). The prior records remain preserved. All eight original source/final frame pairs and six historical scene comparison groups were newly inspected. [Timing audit](../artifacts/final-source-evidence/timing-audit.json).

The new private academic gallery loaded all 54 authentic images and Chrome advanced the approved video playhead to 0.16868 s at 1920 × 1080, reporting the exact duration. [Actual local playback and image-load evidence](../artifacts/academic-excellence-validation/browser-playback.txt).
