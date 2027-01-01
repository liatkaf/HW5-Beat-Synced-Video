# Creative and technical decisions

## Actual decisions and alternatives

| Decision | Alternative evaluated | Rationale and feedback | State |
|---|---|---|---|
| Select Version B (120 BPM requested, 119.0876 measured, 42.421 s) | Version A (108 requested, 107.9581 measured, 59.053 s) | [Controlled experiment](../music-experiment.md): B has 95.24% supported beat coverage vs A 92.45%, with a shorter duration and steady editing grid. Liat explicitly approved B. Liat also confirmed a separate PROMTIM ? PROMPTIM spelling correction. | Approved |
| Original continuous cinematic 3D comedy in one university world | Generic collage of unrelated visuals was considered unsuitable in the project brief; no separate alternative visual render exists | Liat requested consistent identities, same environment, exaggerated and affectionate humor and original fictional interfaces. | Approved with corrections |
| Character identity and expressions | Provisional outfits/personality and incidental thumbnail variations | Liat confirmed wavy light blonde/blue-eyed Liat in purple with no head covering, and blonde/green-eyed Livnat in cream, navy skirt and consistent partial fabric head covering. Original reference preserved; production must enforce consistency. | Approved |
| Five fictional token blocks | Incidental inconsistent block counts visible in planning imagery | The explicit five-block depletion and symbolic one-token refill supersede the incidental generated reference details. | Approved |
| Substantial licensed screen compositions inside the original animated world | Unrelated photorealistic full-screen interruptions; branded Dell laptop option | Visual continuity and licensing. The laptop option was rejected in [initial source research](../media-candidates.md). Exact qualifying clip category still requires confirmation. | Sources pending |
| Canonical clock video and documented-duration substitutes | Initial stock-01 /photo/ link, stock-05 and stock-08 with incomplete duration metadata | Rechecked actual video pages; stock-01 is a video with 17 s duration; replaced stock-05 and stock-08 with matching documented-duration candidates. | [Revised approval pending](phase4-source-approval.md) |
| Absolute frame-aligned cut positions | Independent rounding of cumulative durations | Proposal uses 15 supported interior cuts and 1273 frames at 30 fps, 0.5 frame max quantization deviation, zero gaps. Avoid four unsupported beat estimates. | Proposal verified, actual singing pending |
| Human line timing validation | Unverified estimated lyric timestamps | No local transcription model available; review tool records playback observations with exact song hash and produces only reviewed SRT data. | Human review pending |
| Controlled layered motion using clean original scene images, independently moving screens and effects | Upscaled storyboard crops/static slide show | Original generated planning sheets have limited per-panel resolution. Three local native-resolution scene frames prepared for later motion/compositing; actual rendering is not yet verified. | Production pending |

## Lessons recorded so far

- The intended tempo variable did not produce exactly the requested BPM; measuring actual supported attacks is essential.
- A beat-aligned proposal can be verified numerically before the sung section alignment is known, but it cannot establish accurate subtitle timing.
- Research metadata and license statements are not equivalent to a decoded acquired clip or human source approval.
- Preserving a planning sheet and originating new higher-resolution production scenes supports visual continuity without misrepresenting static artwork as actual animation.

These are documented project observations; the lecturer's final three student-authored reflection sentences are still due. No unrecorded Livnat feedback, human listening or alternative visual assets are invented.

## Phase 4 observed production lessons

- A byte-identical migrated asset can still be an incomplete file: FFprobe detected the second preview’s missing MP4 container metadata. The prior verified preview and its hashes supported recovery.
- A correctly written Hebrew SRT can render mixed Latin/Hebrew segments in the wrong visual order. Inspecting actual frames led to explicit RTL embedding in a derived render file while preserving the original human-reviewed SRT.
- Actual rendered UI cards exposed positional collisions. Staggering simultaneous card rows fixed the overlap without changing the timeline or soundtrack.
