# Phase 4 publication audit

## Release eligibility

The actual local final cut has been completed and validated. This release carries the source code, approved source and review metadata, beat-aligned timelines, cues, credits, actual validation results, prompts and development decisions. The three original production frames S03, S08 and S16 have individual Liat approval and original ImageGen provenance. The corresponding decoded final-frame evidence uses those individually approved, original images and the approved original lyrics; those frames contain no licensed stock footage. Their C2PA provenance chunks are retained on the original images. Other production scene frames and full-film screenshots remain local pending individual public-asset review. The final MP4, source recordings, raw stock, lecturer originals, local cache, credentials, private user data and raw unapproved assets are excluded. The public prompt copy marks both workstation paths as redacted while the exact prompt is retained in the ignored local archive.

## Repository preflight

Authenticated GitHub identity verified as `liatkaf`, repository visibility PUBLIC. Before release, remote main was `40f7d8cfd67acb85020391cbc1da8253a82b0e8a` and Livnat’s independent `greenlivnat-patch-1` branch was `09d869980fc87bf6a06438191c8b444d4edd3afa`. The copied local checkout matched the remote main. Only a fast-forward main update is authorized. The fast-forward release and anonymous verification completed successfully.

The verified [production report](phase4-production-report.md) records the local movie and its actual SHA-256. The [strict verification](../artifacts/phase4-validation/final-verification.json) and [original checker](../artifacts/phase4-validation/check-project.txt) are actual results from the corrected film.

## Actual release and public verification

- Production release [ffbe27a](https://github.com/liatkaf/HW5-Beat-Synced-Video/commit/ffbe27abcd3e37620d7022f030ca0a782f9aa96d) pushed as a direct fast-forward from 40f7d8c. Remote main matched the exact release SHA; Livnat’s independent branch remained at 09d8699.
- The exact 51 staged files passed `git diff --cached --check`. Audit verified 117 repository-relative Markdown links against tracked targets, all seven staged PNGs had valid CRCs and no textual/EXIF metadata, and no restricted media or private/credential patterns were detected in the staged content.
- Independent anonymous HTTPS requests returned HTTP 200 for the public repository and ten key raw artifact URLs. Each retrieved artifact’s Git blob hash matched the committed file. [Exact anonymous verification record](../artifacts/phase4-validation/public-verification.json).
- The release preserves the complete local production and the separately approved public development materials. The original project on the previous drive was not deleted.
