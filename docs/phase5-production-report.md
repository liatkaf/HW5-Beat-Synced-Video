# Phase 5 production report

The original baseline remains byte-identical at SHA-256 `7bedc5f169ce6ba494bb9c150f56f00aa6afaf888500998b57019e9dead106cc`. The approved audio SHA-256 remains `91dcc65a90a20adaefecb7453fe929384674003469700df8658060ea5c1fb656`. The improved separate final-v2.mp4 is 26,094,903 bytes and its SHA-256 is `83e55b4aced774135e69079f5ff3d61a6fee7830392f34a35cb378b4df4f0916`. The full-film replacement experiment also rendered separately. All three fully decoded, 1,273 frames at 30 FPS, 42.433333 s, 33.333 ms A/V difference and zero-lag waveform correlation 0.99919056. No source music or artwork generated or replaced. Drive D was used for all heavy work, and the original project on C was left intact.

[Actual measurements](../artifacts/phase5-validation/verification.json) · [Creative report](phase5-creative-improvement.md) · [Subtitle report](phase5-subtitles.md) · [Replacement report](phase5-replacement.md) · [Red Team audit](phase5-red-team.md).

## Approved scene comparisons

| Original cut | Improved cut |
|---|---|
| ![S08 original](../artifacts/phase5-validation/before-S08.png) | ![S08 improved](../artifacts/phase5-validation/after-S08.png) |
| ![S16 original](../artifacts/phase5-validation/before-S16.png) | ![S16 final payoff](../artifacts/phase5-validation/after-late-S16.png) |

## Reproduction

Use the existing Phase 4 storage and FFmpeg configuration scripts. The actual one-command renderer accepts the JSON timeline and output path; see the replacement report. The local review page is `work/phase5-review.html` and contains the two videos, full original storyboard, authentic before-and-after frames, final Hebrew transcript, numerical results and submission checklist. To open it in Chrome from the local project root:

```powershell
Start-Process -FilePath "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe" -ArgumentList "--user-data-dir=$PWD\work\phase5-chrome-profile", "file:///$($PWD.Path.Replace('\','/'))/work/phase5-review.html"
```

The full rendered movies are retained locally. No Moodle submission was performed.

## Verified public release

The [Phase 5 production commit 052e4ee](https://github.com/liatkaf/HW5-Beat-Synced-Video/commit/052e4ee851efb06876b3a8600c9ca9222f2364e1) was pushed as a direct fast-forward of the previous Phase 4 audit commit. GitHub identity `liatkaf` and PUBLIC visibility were verified. The exact 30 staged files passed the content audit: 130 relative links, four PNG metadata/CRC checks and no restricted paths or private/credential patterns. Anonymous repository access returned HTTP 200 and ten exact artifact Git blob hashes matched the committed versions. [Actual public verification](../artifacts/phase5-validation/public-verification.json). Livnat’s branch remained at `09d869980fc87bf6a06438191c8b444d4edd3afa`. The original storyboard and character artwork remain present from the earlier approved releases. No movie, source recording, raw stock or lecturer-owned file was published.

## Phase 6 continuation (student rejection)

The student explicitly rejected the Phase 5 visual approach due to insufficient storyboard fidelity. The historical film, metrics and source files remain intact; the [Phase 6 storyboard-driven rebuild](phase6-production-report.md) is the new master. Prior numerical validation does not imply student creative approval.
