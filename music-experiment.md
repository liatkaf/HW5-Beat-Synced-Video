# Phase 2B — Controlled music experiment and candidate analysis

**JUST ONE MORE PROMPT / לבנת וליאת נגד הטוקנים** · LIATLVNT

Status: both candidate recordings analyzed; final selection and production handoff await explicit human approval.

## 1. Source inventory and integrity

| Field | Version A | Version B |
|---|---|---|
| Original filename | `song_A_Livnat_108BPM.mp3.mp3` | `song_B_Liat_120BPM.mp3.mp3` |
| Creator (student-provided) | Livnat | Liat |
| Requested tempo | 108 BPM | 120 BPM |
| Bytes | 1,280,710 | 989,861 |
| SHA-256 | `a3879a4f78a8c5dde16701f723a89ceec0e32bce04e85bcceb6ea3b848a08fbe` | `91dcc65a90a20adaefecb7453fe929384674003469700df8658060ea5c1fb656` |
| Format | MPEG-1 Layer III, stereo, 48 kHz | MPEG-1 Layer III, stereo, 48 kHz |
| Complete MPEG frame scan | 2,462 frames; 59.088 s encoded frame duration; zero trailing bytes or truncated frames | 1,769 frames; 42.456 s encoded frame duration; zero trailing bytes or truncated frames |
| Decode verification | Full PCM decode, 2,834,544 stereo frames at 48 kHz | Full PCM decode, 2,036,208 stereo frames at 48 kHz |

The filenames and student attribution establish the version mapping. B's ID3 title explicitly identifies Version B and 120 BPM. Both MP3s contain Suno provenance comments and distinct generation identifiers. The common artist account metadata does not independently establish composer or performer identity. The two source hashes were rechecked after analysis. Both originals and all decoded and mixed audio stay local under Git ignore rules.

The normal-terminal FFmpeg installation is inaccessible in the Codex sandbox. Windows Media Foundation decoded the existing local MP3s completely into separate 16-bit PCM stereo WAV copies. The unchanged Phase 2A analysis approach then measured those copies with Python 3.11.9 and NumPy 2.4.6. The decoded durations differ from the encoded frame durations by 35 ms each, consistent with decoder padding/trim behavior; reported measurements use the decoded sample clock. The decoder and per-source metadata are saved locally with source hashes. The optional direct FFmpeg cross-check script can verify the alternative decoder in the normal terminal without selecting a track.

## 2. Actual measured comparisons

| Measurement | Version A | Version B |
|---|---:|---:|
| Creator | Livnat | Liat |
| Requested BPM | 108 | 120 |
| Measured BPM | 107.9581 | 119.0876 |
| Measured minus requested BPM | -0.0419 (-0.04%) | -0.9124 (-0.76%) |
| Decoded duration | 59.053 s | 42.421 s |
| Audio-supported beat timestamps exported | 98 | 80 |
| Candidate grid positions / supported coverage | 106 / 92.45% | 84 / 95.24% |
| First / last detected beat | 0.386 / 57.122 s | 0.718 / 41.386 s |
| Detected beats in first 5 s | 9 | 8 |
| Unsupported interior / boundary positions | 5 / 3 | 2 / 2 |
| Mean interval per ordinal beat | 0.556058 s | 0.502063 s |
| Interval standard deviation per ordinal beat | 58.0699 ms | 54.9366 ms |
| Longest observed gap between supported beats | 1.646 s | 1.020 s |
| Strongest periodicity autocorrelation score | 0.2149 | 0.3481 |
| Maximum residual against fitted absolute grid | 116.3008 ms | 107.0017 ms |
| Maximum nearest-frame quantization error at 30 fps | 16.6667 ms | 16.6667 ms |
| Maximum nearest-frame to independent local waveform attack | 29.6667 ms | 28.4167 ms |
| Actual click sample placements verified | 98/98, 0-sample maximum error | 80/80, 0-sample maximum error |
| 30–60 second compliance | Pass | Pass |
| Preferred 45–55 second target | 4.053 s above target | 2.579 s below target |
| Technical editing suitability | Usable after review; larger gaps and smaller duration margin | Preferred candidate after review |

The strongest onset autocorrelation candidates were 108.0412 BPM and 119.0466 BPM before phase and attack-time fitting. The requested 12 BPM difference produced an actual difference of 11.1295 BPM. The measured tempo of A is closer to its request; B is measurably faster and has stronger periodicity, higher coverage, shorter maximum gaps and slightly less interval deviation. The analysis shows several local onset deviations from a constant grid, which must be reviewed before editing. The closest-frame error is a quantization measurement, not a rendered-cut synchronization measurement. The local attack comparison is an independent numerical timing check, not proof that every attack is the musically intended beat.

The initial strict analyzer rejected A because two consecutive interior positions were unsupported. B initially passed with 82 positions including two explicitly interpolated positions. To compare only measured audio evidence, the existing analyzer was extended with an optional `--candidate-review` mode that preserves supported timestamps without interpolation and reports all omitted positions. Both final comparisons use this same mode with no BPM hint. The strict default behavior is retained. A has five interior gaps (grid estimates approximately 5.38, 15.93, 18.16, 49.83 and 50.38 s) and three unsupported tail positions. B has two interior gaps (approximately 2.17 and 6.20 s), an unsupported opening position and one tail position. The opening detections are actual supported attacks, so neither candidate invents a beat at zero. The candidate waveforms identify omitted review positions with dashed gold marks.

![Measured candidate comparison](artifacts/music-experiment-comparison.png)

## 3. Controlled experiment and lyric evidence

Liat states that Livnat created A, Liat created B with Suno Reuse Prompt, the intended single changed parameter was requested tempo (108 to 120 BPM), and lyrics and musical style were retained. The available embedded USLT lyric tags independently establish 10 nonempty lyric lines, excluding section headings, in each recording. They contain `[Verse]` (4 lines), `[Chorus]` (4 lines) and `[Outro]` (2 lines). Whitespace-delimited word counts are **7, 4, 6, 6, 7, 7, 5, 4, 7, 6** for both, with no line exceeding seven words. Actual sung-word clarity or completeness still requires listening.

Comparing the embedded lyric lines after ignoring blank lines reveals one character discrepancy: A contains `PROMTIM` whereas B contains `PROMPTIM` (one inserted P, lyric line 7). The substantive lyrics and structure otherwise match. This is recorded as an observed difference, not assumed to be a human modification. Liat should confirm whether this was a manual typo correction, whether it occurred before or during Reuse Prompt, and provide the original and edited line plus the rationale. If it was modified during the experiment, the strict claim of exactly one changed input variable needs clarification. The exact Suno style and version prompts were not provided; style retention and requested BPM remain student-stated. The different actual duration, vocal delivery, arrangement, timbre or structure may naturally arise from stochastic music generation; none of those extra properties is claimed to be a controlled prompt change or independently heard here.

## 4. Lecturer requirements assessment

| Requirement | A | B | Evidence / qualification |
|---|---|---|---|
| 30–60 second original song | Pass for duration | Pass for duration | Newly provided local Suno-generated recordings, distinct hashes; original-song provenance from students and embedded tags, redistribution rights not independently verified |
| Clear measurable beat | Measured; review needed | Measured; review needed | Stronger periodicity for B; sparse supported timestamps and flagged gaps for both |
| 8–12 lyric lines | Pass (10) | Pass (10) | Embedded USLT text, nonempty lines excluding section tags |
| Maximum seven words per line | Pass (max 7) | Pass (max 7) | Whitespace-delimited words as written (hyphenated token counted as one) |
| Verse, chorus, ending | Present in text | Present in text | Verse/Chorus/Outro tags; performance section timing not yet verified |
| At least two versions | Pass | Pass | Different supplied recordings and separate provenance identifiers |
| Exactly one intentionally changed parameter | Student-stated | Student-stated | Tempo intended; minor embedded spelling difference and missing exact prompts require clarification |
| Genuine manually modified lyric | Unverified | Unverified | Observed single-character difference is not proof of a student edit; obtain draft and edit rationale |

No recording needs an automatic trim or modification to meet the mandatory duration range. If strict identical-input experiment evidence is not available, document the minor discrepancy transparently and retain both originals. If needed, a future experiment using exactly the same finalized lyrics and style prompt with only the tempo changed can be arranged by the students after review. No additional song generation was performed in Phase 2B.

## 5. Recommendation and approval gate

**Technical recommendation: Version B**, because it gives more margin below 60 seconds, stronger measured periodicity, higher supported-beat coverage and fewer and shorter gaps. A remains viable and is closer to its requested BPM; it also offers more total editing time. Both versions need listening and gap review before actual timing is approved; neither is designated as final yet.

Liat's independent listening checklist for A and B:

- Hebrew lyric clarity and whether all ten intended lines are sung.
- Vocal quality and pronunciation, especially mixed Hebrew/English words.
- Humor, personality and emotional delivery.
- Energy and tempo appropriate for the planned cinematic 3D animated satire.
- Audible pulse, intro and outro, and whether local click markers feel early, late or missing.
- Preference for the stronger overall version; confirm if B's shorter duration is acceptable.
- Confirm the inserted P in the lyric and supply the actual human edit evidence; confirm exact style/prompt records or disclose that they are unavailable.

Local review outputs (not public) are in `work/phase2b/A/review-final/` and `work/phase2b/B/review-final/`, each containing `beats.json`, `beats.png`, `beat-analysis.json` and `click-track.wav`. The original source MP3s are retained at the root. The temporary click-track WAVs can be opened directly in Windows Media Player or the default audio player. Earlier strict and candidate runs and local source integrity manifests remain preserved. No human listening or approval is claimed.

## 6. Next production handoff after explicit selection

Keep both originals unchanged. Copy only the approved source to the ignored local `song.mp3`; review missing grid positions and the actual sound before designating its final beats. Use the reusable analyzer, supplying the selected audio and creating production `beats.json`, `artifacts/beats.png`, `artifacts/beat-analysis.json` and a local `work/production-click.wav`. If a definitive grid needs corrections, record them with a reviewer and avoid filling unsupported timings automatically. The candidate diagnostic directories remain isolated and must not be copied into production as a substitute for approved beat data. Once the song and final grid are approved, Phase 3 can begin. No final storyboard or rendering has started.

## 7. Verification and reproducibility

The lecturer checkers and example are unchanged. Both candidate beat files satisfy the original schema, BPM range and strict monotonic playable boundaries. Both click-track WAVs preserve decoded duration, with all intended clicks verified at sample precision. The 13 existing Phase 2A tests and one new candidate-review regression passed (14 total), with the actual output in [artifacts/phase2b-test-results.txt](artifacts/phase2b-test-results.txt). The new test ensures two consecutive unsupported beats still fail in strict mode and are omitted, rather than invented, in candidate mode. The aggregate chart is reproducible using `scripts/plot-music-experiment.ps1` from local diagnostics. Direct FFmpeg/uv is blocked in the current sandbox; a syntax-validated optional [normal-terminal cross-check script](scripts/verify-production-candidates.ps1) preserves both source hashes and creates a separate local candidate run. Full decoded analysis using Windows Media Foundation already succeeded. Only aggregate metrics, documentation, reusable code and test evidence are eligible for public release; no MP3, PCM copy, embedded lyric metadata, raw beat grid, waveform or click audio is included in the public commit.
