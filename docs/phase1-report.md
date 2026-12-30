# Phase 1 verification — 2026-12-30
Project root. Both archives inspected and extracted after path/collision checks. Original README and .gitignore preserved byte-for-byte under lecturer-materials. Original scripts, examples, practice assets and sources header preserved.
Slides read throughout theory and 13 stages. Demo metadata 36.0330078125 s, 1280×720, 30 fps, audio present; 11 sampled frames show title at ~3.57s, overlay and subtitle at ~7.14s, chorus subtitle ~21.43s and closing text ~28.57s. Slides describe on-beat cuts and doubled chorus pace; exact cut timing/audio not independently measured. Reference only.
| Tool | Actual result |
|---|---|
| Git | 2.54.0.windows.1 |
| Node | 24.22.1 |
| Codex | 0.180.0 |
| gh | 2.106.1 (2026-12-04), explicit Program Files path |
| Python | 3.11.9 via existing graphifyy Python; default alias unavailable |
| uv | student confirms command works in normal terminal; exact version captured in artifacts/tool-versions.txt |
| FFmpeg/FFprobe | student confirms both found and required filters pass in normal terminal; previously reported FFmpeg 9.1, exact versions captured in artifacts/tool-versions.txt |
| winget | alias inaccessible |
| GitHub connector | liatkaf verified, proposed repo 404 |
| GitHub CLI auth | network socket forbidden |
Initial sandbox attempt: uv access denied; unchanged checker run via available Python returned NOT READY. Superseded for the normal Windows environment by Liat's successful original command below. Authentic screenshot and output captured by the normal-terminal publication script (artifacts/env-ready.png and artifacts/env-ready.txt). Git initialized main; sandbox ownership requires per-command safe.directory. Remote preparation initially deferred because slides describe individual classroom work. Liat clarified on 2026-12-30 that Homework 5 is paired; the shared LIATLVNT submission-format blocker is cleared. Moodle instructions have not been independently inspected. Latest student instruction changes intended repository visibility to public; the slides' private-default instruction is historical context.
Original checker SHA256 check_env.py B350BE3624FBB068578D595A3DED28EDC32FE75CFC644FBF8D6DE93ADB032952, check_project.py 014DF771A137EE1A92D862AA4F2C15B2D93952AFFA7D3566006FE328B592458C.


## Student-confirmed READY (2026-12-30)
Liat ran the unchanged lecturer command in normal Windows PowerShell and supplied this exact output. This is student-provided verification, independent sandbox rerun remains unavailable.

```text
OK      ffmpeg
OK      ffprobe
OK      git
OK      ffmpeg can do: transitions between clips (xfade)
OK      ffmpeg can do: putting a picture on top of the film (overlay)
OK      ffmpeg can do: animated text (drawtext)
OK      ffmpeg can do: burning subtitles into the picture (subtitles)
OK      an agent in the terminal: codex

READY - go to step 2.
```

Git staging attempted with per-command safe.directory; .git/index.lock creation denied. GitHub CLI API connection denied by sandbox; GitHub connector has no repository creation operation. No commit, push, public repository creation or screenshot claimed. The publication script is intended for normal Windows PowerShell and uses no installation operations.

## Phase 1 publication preparation
The full prompt archive was recovered from the conversation; the original is preserved in ignored work/PROMPTS-original.md and public PROMPTS.md redacts the local absolute path. Request 5 supersedes the earlier private visibility direction. Audited all 19 currently eligible files against an explicit allowlist; Git's unignored file list matched exactly, no common credential-pattern matches were found, and original checker hashes match. Git staging is denied by the protected .git directory. Browser access host was unavailable; no remote creation could be verified. The normal-terminal publication script has passed PowerShell parser validation; end-to-end execution is pending. It captures actual checker output and terminal pixels, records versions, verifies the authenticated GitHub account and public visibility, guards existing remote history, stages only approved paths, commits with the GitHub noreply identity, pushes without force and compares local HEAD with remote main. It records the verified result locally in artifacts/phase1-publication.local.txt.

From a visible normal Windows PowerShell terminal, run:

```powershell
Set-Location -LiteralPath (Join-Path $env:USERPROFILE 'AI-Course\L10')
powershell -NoProfile -File .\scripts\publish-phase1.ps1
```

## Public publication revision
The student explicitly requested public visibility and greenlivnat write access. Public release excludes original lecturer checkers, examples, archives, practice/demo media, credentials and original downloaded material. Those starter files are preserved locally. The publication script audits approved files, historical Git trees and commit identity, requires visual inspection of authentic terminal screenshots, stages only approved files, verifies anonymous API access and remote commit equality, then requests collaborator access. Actual publication and acceptance are pending normal-terminal execution.

PowerShell 5.1.26100.10248 validation: public publication script parsed successfully; 15 existing public-approved files matched Git's unignored file list exactly; synthetic credential, personal path and personal email inputs were rejected. Actual local history audit passed with zero commits. The unchanged lecturer checker SHA-256 values still match. Public allowlist adds only the reviewed authentic screenshot, checker output and version evidence when the script is run. The empty starter sources template remains local until populated with reviewed project credits. Existing repositories with non-public visibility or divergent history are refused to avoid unintended disclosure. GitHub public access, remote synchronization and invitation acceptance are runtime results, not yet verified.
