# Phase 2A — Reusable beat detection

## Lecturer contract

The unchanged local `beats.example.json` specifies a JSON object with numeric `bpm` and an array `beats` of timestamps in seconds. The original `check_project.py` requires BPM between 60 and 200 inclusive. It measures each interior timeline cut against its closest beat and accepts a maximum difference of `1.5 / fps`. It also checks contiguous timeline slots to `0.5 / fps`, changing cut pace, and a non-cut transition. At 30 fps the cut threshold is 50 ms. The project targets at most one frame (33.33 ms), with absolute nearest-frame conversion `floor(t * fps + 0.5)` giving at most half a frame of quantization error. Timeline or film synchronization remains a later-phase test.

The pipeline adds strict finite numeric fields, a nonempty array, strictly increasing timestamps, and the half-open audio duration interval `0 <= t < duration`. Both original checker scripts and the example remained byte-identical to the starter archive.

## Implementation

`scripts/analyze_audio.py` accepts a PCM WAV directly or uses FFmpeg for other audio formats such as MP3. It reads the decoded sample count to measure the duration. NumPy performs multiband log spectral flux at approximately 5 ms hops, autocorrelation for candidate tempos, phase selection, and a fitted absolute beat grid. A 2 ms energy-rise analysis refines each candidate to the actual attack. The opening boundary is retained only when its grid phase and onset energy support it. A separate 3 ms before/after sample-energy check measures local attack alignment. Unsupported interior positions are explicitly marked for review; only an isolated bracketed position may be interpolated. Several missing positions or weak rhythmic periodicity cause a failure rather than an invented beat grid. An optional requested BPM hint selects among audio-supported tempo candidates; the measured BPM is fitted from the detected timestamps. No song-specific intervals, BPM or timestamps are hardcoded.

The detector is designed for a regular beat. A song with variable tempo, a sparse intro, or ambiguous half/double tempo may need review or a BPM hint. The diagnostics flag unsupported positions, spectral-only detections, and alignment deviations above one frame. The waveform uses min/max peak envelopes and an opening zoom, with red markers for directly supported beats and gold for review. The PNG renderer requires no additional plotting package. The click-track generator adds a short decaying click to a copy of the audio at absolute sample positions; it reads the resulting WAV, subtracts the scaled source, and checks the actual audible click count and sample alignment. The source remains intact.

## Actual practice results (2026-12-30)

| Measurement | Result |
|---|---:|
| Source | Lecturer-provided practice-song.wav |
| Audio duration | 57.600 s |
| Sample rate / decoded samples | 44100 Hz / 2540160 |
| Analysis runtime | Python 3.11.9, NumPy 2.4.6 |
| Measured BPM | 99.9999 (approximately 100) |
| Detected beats | 96 |
| First / last | 0.000000 / 57.000454 s |
| Beats in first five seconds | 9 |
| Direct energy attacks / opening boundary | 95 / 1 |
| Spectral-only / interpolated | 0 / 0 |
| Unsupported interior or playable boundary positions | 0 |
| Excluded terminal candidate | 1, at the fitted end near 57.600 s, outside playable beat support |
| Max measured grid residual | 1.1792 ms |
| Max exported timestamp to nearest 30 fps frame | 1.4510 ms |
| Independently checked local attacks | 95 |
| Max beat-to-local-attack difference | 1.4510 ms |
| Max nearest-frame to local attack difference | 0.4308 ms |
| Verified audible clicks | 96 |
| Max click start error | 0 samples |
| Mixed WAV duration | 57.600 s |

No hint was supplied. The strongest spectral autocorrelation candidate was 100.0354 BPM (correlation 0.8724), with weaker half/double or subdivision-related candidates near 200.0873 and 66.6701 BPM. Centered spectral peaks appeared roughly 13 ms before strong actual attacks. The short-window energy refinement aligned the extracted beat times with the WAV attacks, including the opening. The discarded terminal candidate is consistent with the fitted grid arriving at the exact end of the song (approximately 57.599756 s), with no playable onset there. The waveform was visually inspected; both panels show the markers aligned with the onset peaks. The attack comparison is a numerical cross-check, not a human musical-interpretation ground truth. The audible click track was generated and its sample alignment verified; a human listening pass is still recommended before selecting production cuts.

## Run commands (normal Windows PowerShell, project root)

Practice, entirely local:

```powershell
uv run scripts/analyze_audio.py practice/practice-song.wav --output-dir work/practice-audio --click-track work/practice-audio/click-track.wav
uv run --with "numpy>=1.24,<3" python -m unittest discover -s tests -v
```

After Livnat delivers the approved production song, put the authorized local file at `song.mp3`. Run:

```powershell
uv run scripts/analyze_audio.py song.mp3 --output-dir . --waveform artifacts/beats.png --diagnostics artifacts/beat-analysis.json --click-track work/production-click.wav --fps 30
```

If the requested BPM is known and ambiguous candidates require adjustment, supply `--bpm-hint` followed by the real requested BPM. The hint does not replace the measured value. Open the temporary WAV locally and listen through the first, middle, and last sections, checking for an early/late click, skipped intro, or double/half tempo. Confirm the measured grid before the timeline is built. The original `check_project.py` runs later when production beats, timeline and final film exist; running its full checker during this practice-only stage would produce expected missing-file errors.

Actual practice run and tests used the reachable existing Python 3.11.9 with NumPy 2.4.6 because the sandbox does not expose the normal terminal's uv/FFmpeg executables. Native PCM WAV decoding did not need FFmpeg. The production MP3 decoding branch uses FFmpeg and remains to be exercised with actual approved audio in the normal environment. No installations were needed for Phase 2A.

## Evidence and QA

All practice artifacts remain in ignored `work/practice-audio/`: `beats.json`, `beats.png`, `beat-analysis.json`, `click-track.wav`, and `click-validation.json`. The source WAV, clip files, and original lecturer scripts remain local. All 13 unit tests passed, covering invalid/silent audio, empty beat arrays, nonmonotonic/duplicate/nonfinite timestamps, duration boundaries, known synthetic tempos and delayed opening, conflicting paths, practice isolation, WAV decoding, waveform generation, absolute click placement and mocked compressed decoder success/failure. No production beats, BPM, subtitles or video have been generated. The 13-test runner output is preserved in [artifacts/phase2a-test-results.txt](../artifacts/phase2a-test-results.txt). All original practice outputs and a SHA-256 manifest are retained locally in ignored work/practice-audio/ and work/practice-audio-evidence.json. Only technical code, tests, the textual test log and reviewed documentation are eligible for public release.

## Listening and production handoff

From the project root, open the actual local mixed click-track WAV in the default Windows audio player:

```powershell
Start-Process -FilePath (Join-Path (Get-Location) 'work/practice-audio/click-track.wav')
```

Listening is pending. Record the reviewer, date, first/middle/last section findings, and any half/double-tempo or lead/lag issue after listening. Do not mark acceptance from the numerical checks alone.

When Livnat sends the approved creative package, retain her original files and branch, obtain the selected authorized audio locally, and confirm the selected version, requested BPM and student-edited lyric line. Confirm the actual song duration is 30–60 seconds and compare any tempo hint against the measured candidates. Run production analysis with the command above, review the waveform and click track, record the requested versus measured BPM and any approved corrections. Only after the production grid is approved should shot-list or timeline construction start. The approved song and private creative assets must not be published automatically.
