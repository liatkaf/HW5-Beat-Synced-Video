# Prompt archive — LIATLVNT

Student prompts from this project conversation (2026-12-30), with the local absolute path redacted for public publication. The verbatim archive is retained locally in ignored work/PROMPTS-original.md. Earlier visibility instructions are historical and superseded by request 5. Creative prompts pending Livnat handoff.

## Request 1

# HW5 – Phase 1: Project Initialization, Architecture and Technical Foundation

## 1. Role and working methodology

Act as my autonomous Senior Software Engineer, AI Video Pipeline Developer, DevOps Engineer and Quality Assurance Lead.

This project is Homework 5 in the Generative AI and Technology Management course at Bar-Ilan University, taught by Dr. Yoram Segal.

Read and thoroughly analyze all attached lecturer materials before executing any work:

- L10-Beat-Synced-Video-Editing_slides.html
- L10-demo.mp4
- L10-starter.zip, if available

Extract the mandatory requirements from the actual lecturer materials. Do not assume that requirements from previous assignments automatically apply.

The demonstration video is a reference for understanding the workflow and editing principles. Do not reproduce its soundtrack, visuals or creative content.

## 2. Team and collaboration

This is a collaborative assignment.

- Students: Liat and Livnat
- Group identifier: LIATLVNT
- Liat's GitHub username: liatkaf
- Livnat's previously used GitHub username: greenlivnat

Liat uses ChatGPT and Codex and is responsible for:

- Technical infrastructure.
- Software development.
- Automation.
- Beat detection.
- FFmpeg video processing.
- JSON-driven editing.
- Visual effects implementation.
- Testing.
- GitHub integration.

Livnat uses Claude and is responsible for:

- Creative direction.
- Hebrew lyrics.
- Music production planning.
- Suno song selection.
- Storyboard.
- Visual direction.
- Media selection and licensing.

We are producing one unified project, one original music video, one shared repository and one final report.

The creative deliverables are being developed in parallel by Livnat and Claude. Do not independently replace their creative work.

## 3. Project identity and creative concept

Project title:

**JUST ONE MORE PROMPT**

Hebrew title:

**לבנת וליאת נגד הטוקנים**

The video is a humorous musical satire about two university students navigating a Generative AI course.

The existing original Hebrew lyrics written by Livnat reference:

- Wednesday classes at 15:00 with Dr. Yoram.
- Learning new applications and AI tools.
- Running out of tokens.
- Endless prompts and assignments.
- AI hallucinations.
- Technical errors.
- Deadlines.
- Frustration and exhaustion.
- The determination to keep trying.

The artistic direction is cinematic 3D animation, exaggerated humor and personal storytelling.

The tone should be humorous, self-deprecating, affectionate and respectful.

The original song will be shortened by Livnat and Claude to comply with the lecturer's constraints.

Do not generate replacement lyrics or finalize the music during this phase.

## 4. Technical environment

Operating system: Windows.

Expected project directory:

[local project directory]

Proposed GitHub repository:

liatkaf/HW5-Beat-Synced-Video

FFmpeg was previously installed and successfully verified:

FFmpeg version 9.1 full build.

Git, GitHub CLI, Python, Node.js and Codex were available during previous coursework. Verify their actual current availability.

Do not modify any previous assignment, including L10-Fullstack.

If the proposed project directory already exists, inspect it carefully and preserve all existing work. Do not overwrite unrelated files.

## 5. Environment validation and starter kit

Perform the following operations:

1. Locate the lecturer's L10-starter.zip in the provided attachments or Downloads folder.
2. Inspect its contents before extracting it.
3. Safely extract the starter kit into the dedicated project directory.
4. Identify and preserve the lecturer's original scripts, examples and templates.
5. Verify the installation and functionality of:

- FFmpeg
- FFprobe
- Python
- uv
- Git
- GitHub CLI

6. Install missing required dependencies when permitted.
7. Run the lecturer's original environment validation:

uv run check_env.py

8. Verify that the final environment status is READY.
9. Capture an authentic screenshot of the READY result if genuine screenshot capabilities are available.
10. Record exact tool versions and validation results.

If L10-starter.zip is unavailable, do not create fake replacements for lecturer-provided files.

Continue with all independent documentation and architectural preparation, and clearly report the missing starter kit as a blocker.

## 6. Requirements engineering

Create a complete, traceable requirements matrix based on the lecturer's actual presentation.

At minimum, verify and document the following requirements:

- Original music video lasting 30–60 seconds.
- Preferred project target: 45–55 seconds.
- Original Hebrew song as the leading track.
- Between 8 and 12 lyric lines.
- Maximum 7 words per line.
- At least one lyric line manually modified by a student.
- Two song versions differing by exactly one controlled variable.
- Documentation of requested BPM versus measured BPM.
- Beat detection based on actual audio analysis.
- beats.json containing measured beat timestamps.
- A waveform visualization with marked beats.
- Shot list requiring human approval before media acquisition.
- At least 8 distinct licensed video clips.
- Complete sources.csv with clip, URL, creator, license and approver.
- A JSON-driven editing timeline.
- Consistent video dimensions and frame rate.
- Muted original audio from visual clips.
- Beat-synchronized cuts with maximum deviation of 2 frames.
- Faster cuts during the chorus.
- Video duration matching the song within 2 frames.
- At least one special transition.
- At least one additional visual overlay.
- Synchronized Hebrew lyrics subtitles.
- Animated opening title with entrance, hold and exit.
- One-command reproducible video rendering.
- Verification using the lecturer's original check_project.py.
- Replacement of one clip through timeline.json without modifying rendering code.
- Authentic before-and-after evidence.
- Prompt and token usage documentation.
- Complete README covering the lecturer's ten mandatory sections.
- Git repository and security requirements.

Map every requirement to its planned implementation, evidence, validation method and current status.

## 7. Technical architecture

Design a modular, maintainable video production pipeline.

The proposed pipeline should include:

Creative input → Audio → Beat detection → Shot list → Media normalization → Timeline → FFmpeg rendering → Visual effects → Subtitles → Final video → Validation → Evidence

Prepare the technical foundation for the following future capabilities:

### Audio analysis

- Detect measured BPM and actual beat timestamps using an appropriate local Python library.
- Detect or account for beats near the beginning of the song.
- Generate beats.json and beats.png.
- Support an audible click-track validation method.

### Video normalization

- Normalize all video clips to common dimensions and frame rate.
- Preserve visual quality.
- Remove original clip audio.
- Validate source duration and handle insufficient clip lengths.

Recommended initial specification, subject to validation against lecturer requirements:

- Resolution: 1920 × 1080.
- Aspect ratio: 16:9.
- Frame rate: 30 fps.
- Output: MP4 with H.264 video and AAC audio.

### JSON-based editing

Use timeline.json as the single source of truth for editing decisions.

The future renderer must calculate cut positions from absolute timestamps and frame positions.

Avoid accumulated rounding errors and synchronization drift.

Transitions and effects must not unintentionally change total video duration.

### Hebrew subtitles

Prepare a plan for:

- UTF-8 encoding.
- Hebrew right-to-left text.
- Correct punctuation placement.
- Font compatibility.
- High contrast and readability.
- SRT timestamps aligned with actual sung lyrics.

### Verification

Plan objective checks for:

- Beat synchronization.
- Maximum cut deviation.
- Audio and video duration.
- Clip count.
- Missing media.
- Media licensing metadata.
- Subtitle timing.
- Frame rate and resolution.
- Reproducibility.

At 30 fps, the lecturer's maximum deviation of 2 frames corresponds to approximately 66.7 milliseconds.

Do not report production synchronization measurements until actual audio and video exist.

## 8. Creative effects – technical preparation

Prepare an implementation plan for our distinctive creative features.

### Split Screen

Show Liat and Livnat reacting differently to the same fictional AI error.

The split-screen layout should support two independent visual sources while preserving consistent timing.

### Animated Token Meter

Create a future configurable visual overlay representing fictional token consumption.

The meter should visually decrease as the narrative develops.

It must be clearly treated as a fictional storytelling element, not genuine measured API or token consumption.

### Animated Opening Title

Prepare the technical approach for:

JUST ONE MORE PROMPT

לבנת וליאת נגד הטוקנים

The title must enter on a measured beat, remain readable and exit at a defined time.

### Special Transition

Plan a transition representing the shift from student enthusiasm to AI-related chaos.

Ensure the transition does not introduce synchronization drift.

### Chorus acceleration

Support shorter video segments during the chorus to create increased visual intensity.

Do not hardcode actual creative timing or final scene selection before receiving the approved song and storyboard.

## 9. Project documentation and structure

Create or extend the following files without overwriting lecturer-provided materials:

- README.md
- PRD.md
- TASKS.md
- REQUIREMENTS.md
- PROMPTS.md
- ai-usage.md
- diagram.md
- COLLABORATION.md
- .gitignore

Prepare an appropriate project directory structure while preserving the original lecturer starter-kit layout.

Anticipate the following deliverables for later phases:

- brief.md
- lyrics-original.txt
- lyrics.txt
- style.md
- song.mp3
- beats.json
- beats.png
- shotlist.json
- sources.csv
- timeline.json
- timeline.png
- lyrics.srt
- rough.mp4
- final.mp4
- artifacts/

Do not create fabricated production deliverables or misleading placeholder evidence.

Use TASKS.md to distinguish completed, pending and blocked requirements.

Use PROMPTS.md to preserve the complete prompts used during development.

Use ai-usage.md to document AI interactions, purposes, outcomes and actual token usage when available.

When token counts are unavailable, record request counts rather than inventing token estimates.

Use COLLABORATION.md to accurately document Liat's, Livnat's, Codex's and Claude's respective contributions.

Prepare the README structure with the lecturer's ten required sections:

1. Concept and leading track.
2. Song: lyrics, style and versions.
3. Requested versus measured BPM.
4. Visual selection and credits.
5. Editing timeline.
6. Layers, transitions and text.
7. Synchronization evidence.
8. Token and prompt log.
9. Reproduction instructions.
10. Lessons learned.

## 10. GitHub and security

Initialize a local Git repository using main.

Prepare the proposed remote repository:

liatkaf/HW5-Beat-Synced-Video

The remote repository must remain private unless the official Homework 5 submission instructions explicitly require public visibility.

Before creating or modifying a remote repository:

- Verify the authenticated GitHub account.
- Inspect whether the proposed repository already exists.
- Avoid overwriting any existing repository.
- Confirm the applicable submission and collaboration requirements.
- Do not grant access to unverified accounts.

Exclude:

- Downloaded original video clips.
- Lecturer-provided demonstration media.
- Secrets and API keys.
- Credentials and authentication files.
- Dependency caches.
- Unnecessary large temporary media.
- Private personal materials.

Do not publish copyrighted demonstration materials.

Do not make any repository public or upload unreviewed media.

Perform an initial security audit.

Record any remaining publication or collaborator-access steps in TASKS.md.

## 11. Execution plan

Organize the complete assignment into six phases:

Phase 1 – Environment, project initialization and architecture.

Phase 2 – Creative handoff, approved music and actual beat analysis.

Phase 3 – Shot list approval, licensed media and JSON timeline.

Phase 4 – Automated FFmpeg rendering and creative effects.

Phase 5 – Final verification, clip replacement experiment, evidence and documentation.

Phase 6 – Red-team review, security audit, GitHub and submission readiness.

Mark dependencies between Liat's technical workflow and Livnat's creative workflow.

## 12. Autonomous execution rules

You must perform the technical work yourself rather than provide generic tutorials or ask me to manually create files.

Execute independently wherever possible.

- Inspect the actual project.
- Resolve errors automatically.
- Run appropriate tests.
- Verify real results.
- Preserve existing work.
- Make reasonable technical assumptions.
- Document all significant decisions.
- Do not fabricate evidence or claim unperformed tests.
- Ask for human approval only when required by the lecturer or by an actual permission boundary.

If Codex encounters filesystem, network, installation or Git permission restrictions, diagnose the precise cause.

When appropriate, create a safe, reviewed Windows PowerShell script that can perform the blocked operations from a normal terminal.

Avoid unnecessary manual actions and repeated failed attempts.

Do not begin production song generation, download visual media, create final visual assets or render the final video during Phase 1.

## 13. Final Phase 1 report

At completion, provide:

1. Lecturer materials inspected.
2. Starter kit availability.
3. Environment validation and exact versions.
4. READY status and authentic evidence status.
5. Project location.
6. Files created or modified.
7. Complete lecturer requirements checklist.
8. Technical architecture.
9. Planned creative effects.
10. Git and GitHub status.
11. Security audit results.
12. Outstanding blockers.
13. Creative deliverables required from Livnat.
14. Readiness for Phase 2.

Stop after completing Phase 1.

Do not proceed automatically to Phase 2 until Livnat's creative package and selected song are available.

## Request 2

The missing lecturer starter kit, L10-starter.zip,
is now available in the project directory.

Inspect and extract it safely, preserve all original lecturer
files, and resume Phase 1 according to the previous prompt.

Execute all remaining tasks autonomously, run the original
check_env.py, and verify READY status.

Do not overwrite existing work or proceed to Phase 2.
Report any remaining blockers.

## Request 3

Important clarification:

The student has confirmed that Homework 5 is a paired
assignment, even though the lecture slides describe
an individual classroom exercise.

Proceed with one shared project for Liat and Livnat,
using the group identifier LIATLVNT.

Record this as a student-provided clarification.
Do not claim independent verification of the Moodle
submission instructions unless they are available.

Maintain private repository visibility and document
both students' contributions.

## Request 4

Phase 1 update:

The environment blocker has now been resolved.

I successfully executed the lecturer's original environment
validation in normal Windows PowerShell:

uv run check_env.py

Actual output:

OK      ffmpeg
OK      ffprobe
OK      git
OK      ffmpeg can do: transitions between clips (xfade)
OK      ffmpeg can do: putting a picture on top of the film (overlay)
OK      ffmpeg can do: animated text (drawtext)
OK      ffmpeg can do: burning subtitles into the picture (subtitles)
OK      an agent in the terminal: codex

READY - go to step 2.

The paired assignment clarification has already been
documented in your previous update.

Complete all remaining Phase 1 tasks autonomously:

1. Update all project documentation with the verified READY result.
2. Complete the prompt archive.
3. Obtain an authentic READY screenshot through automation.
4. Create the intended private GitHub repository:
   liatkaf/HW5-Beat-Synced-Video
5. Audit, commit and push the approved Phase 1 project files,
   excluding restricted media and sensitive information.
6. Verify repository visibility and synchronization.
7. Mark completed tasks and report genuine remaining blockers.

Do not reinstall FFmpeg, FFprobe or uv.
Do not repeat completed work.
Do not fabricate evidence.

If sandbox restrictions prevent execution, prepare a verified
PowerShell script and provide its exact execution command.

Stop after completing Phase 1.
Do not begin Phase 2 until Livnat's creative package is received.

## Request 5

Update the existing scripts/publish-phase1.ps1 script.

The repository must be PUBLIC, not PRIVATE.

Repository: liatkaf/HW5-Beat-Synced-Video

Required changes:

1. Create the GitHub repository with public visibility.
2. Replace all private visibility checks with public
   visibility checks.
3. Verify anonymous access after publication.
4. Invite greenlivnat as a collaborator with write access.
5. Create a creative/ directory for Livnat's deliverables.
6. Audit all approved files, screenshots and Git history
   before public publication.
7. Exclude credentials, sensitive information, lecturer
   materials and original downloaded media.
8. Preserve all existing security checks, authentic
   screenshot capture and synchronization verification.
9. Validate PowerShell 5.1 syntax.
10. Update the relevant project documentation.

Do not recreate the project or repeat completed tasks.

Provide the exact command for executing the corrected script.

## Request 6

The publication script stopped with git exit code 2.

The following command identified the cause:

git diff --cached --check

Actual output:

PRD.md:5: new blank line at EOF.
README.md:29: new blank line at EOF.
REQUIREMENTS.md:36: new blank line at EOF.
TASKS.md:11: new blank line at EOF.
ai-usage.md:10: new blank line at EOF.
diagram.md:24: new blank line at EOF.
scripts/prepare-environment.ps1:28: new blank line at EOF.

Fix all seven files by removing redundant blank lines
at the end of each file while preserving a single
standard final newline.

Requirements:

1. Preserve all existing file content and encoding.
2. Do not modify the lecturer's original scripts.
3. Do not modify the archived verbatim prompts.
4. Preserve the authentic READY screenshot.
5. Ensure the publication script stages the corrected files.
6. Verify that git diff --cached --check passes.
7. Preserve all security and public-release audits.
8. Do not bypass or disable the whitespace validation.
9. Ensure the publication script can safely resume.
10. Do not reset or delete existing work.

If staging is restricted by the Codex sandbox,
ensure the publication script performs it correctly
when executed in normal Windows PowerShell.

Report the correction and provide the execution command.

## Request 7

Phase 1 publication succeeded.

Public repository:
https://github.com/liatkaf/HW5-Beat-Synced-Video

Published commit: 2c0aaff

The only remaining operation failed with:
function not defined: greenlivnat/0

Investigate and fix the GitHub collaborator invitation
and permission verification logic.

Check whether an invitation already exists before
sending another one.

Ensure greenlivnat receives write access after accepting
the invitation.

If necessary, create a separate PowerShell script
for this operation only.

Do not recreate the repository, repeat publication,
recapture screenshots or modify completed work.

Report the invitation and acceptance status.

## Request 8

# Phase 2A – Beat Detection and Audio Analysis Pipeline

Continue the existing HW5 project.

Project: JUST ONE MORE PROMPT – לבנת וליאת נגד הטוקנים

Group: LIATLVNT

Repository:
https://github.com/liatkaf/HW5-Beat-Synced-Video

Phase 1 has been completed and published. The lecturer's environment checker returned READY.

Livnat is currently working with Claude and Suno on the original production song.

Do not wait for the production song. Develop the reusable audio analysis pipeline using only the lecturer-provided practice song.

## Tasks

1. Inspect the lecturer's original beats.example.json and check_project.py.
2. Identify the required beat-data schema and validation rules.
3. Implement a reusable Python audio analysis script.
4. Measure the practice song's actual duration and BPM.
5. Detect beat timestamps from the audio, including the opening section.
6. Generate a schema-compatible beats.json for the practice run.
7. Generate beats.png showing the waveform with detected beats.
8. Implement a temporary click-track validation method.
9. Verify beat accuracy and investigate missing or inconsistent detections.
10. Ensure the implementation can analyze any subsequently provided original song without modifying the source code.
11. Use absolute timestamps to avoid accumulated synchronization errors.
12. Aim for a maximum editing deviation of one frame, since the lecturer's checker enforces a stricter tolerance than the slides.
13. Implement automated tests for invalid inputs, empty beat arrays, non-monotonic timestamps and duration boundaries.
14. Document the exact commands required to analyze the final production song.
15. Update README.md, TASKS.md, PROMPTS.md and ai-usage.md.

Keep practice artifacts clearly separated from production artifacts.

Do not publish the lecturer's practice audio or video files.

Do not modify the lecturer's original validation scripts.

Do not invent production BPM, subtitle timing or beat timestamps.

Perform all technical work autonomously. Resolve issues and verify results independently.

If sandbox restrictions prevent real audio analysis, prepare a verified PowerShell execution script for normal Windows PowerShell.

Report actual results, tests performed and remaining blockers.

Stop after completing Phase 2A. The production analysis will begin once Livnat provides the approved song.

## Request 9

Excellent. Complete the Phase 2A handoff.

1. Provide the exact local path and playback command for
   the actual practice click-track validation file so I
   can perform the lecturer's required listening review.

2. Preserve the 13 successful automated test results
   and measured practice diagnostics.

3. Audit, commit and push the reusable analysis code,
   automated tests and updated documentation to GitHub.

4. Exclude all lecturer practice audio, video files and
   restricted practice artifacts from publication.

5. Preserve Livnat's independent creative branch and
   do not overwrite her contributions.

6. Verify repository synchronization and report the
   actual commit hash.

7. Prepare for receiving the production song.

Do not invent human listening approval.
Do not generate production beat data before receiving
the approved production song.
Do not begin final timeline construction yet.

## Request 10

Project responsibility update:

Liat is now responsible for finalizing the original Hebrew
lyrics and producing the selected song in Suno.

Livnat will assist with media research, licensing
documentation and independent creative review.

Do not wait specifically for Livnat's song delivery.

The final production song will be supplied by Liat.
Update COLLABORATION.md and TASKS.md accordingly.

Preserve Livnat's genuine contribution as the original
lyric author.

## Request 11

# HW5 – Phase 2B: Production Song Analysis and Controlled Music Experiment

Continue the existing project:

**JUST ONE MORE PROMPT – לבנת וליאת נגד הטוקנים**

Group: LIATLVNT

Repository:
https://github.com/liatkaf/HW5-Beat-Synced-Video

Project directory:
[local project directory]

## Current status

- Phase 1 has been completed and published.
- Phase 2A has been completed and published.
- The reusable beat detection pipeline passed all 13 automated tests.
- Both original production song versions have now been downloaded and placed in the local project directory.
- Livnat created Version A.
- Liat created Version B using Suno's Reuse Prompt feature.
- The intended controlled variable was the requested musical tempo:
  - Version A: 108 BPM.
  - Version B: 120 BPM.
- The lyrics and musical style were retained when producing Version B.

Do not wait for additional music delivery from Livnat.

## 1. Locate and preserve the production audio files

Inspect the project directory and identify the two newly added audio files.

For each file:

- Verify format and integrity.
- Record its exact filename.
- Record its SHA-256 hash.
- Identify the associated song version using filenames and available metadata.
- Preserve the original files without modification.
- Ensure raw audio files are excluded from the public repository.

If the available evidence cannot establish which file corresponds to which version, document that uncertainty instead of guessing.

## 2. Analyze both versions independently

Use the existing, validated scripts/analyze_audio.py pipeline.

Run actual audio analysis on both production songs.

For each version, measure:

- Actual duration.
- Actual BPM.
- Number of detected beats.
- First and last beat timestamps.
- Beat interval consistency.
- Opening beat detection.
- Tempo stability.
- Frame quantization error at 30 fps.
- Suitability for synchronized editing.

Generate separate analysis files and waveform visualizations for both versions.

Use separate candidate output directories to prevent overwriting existing artifacts or generating ambiguous results.

Validate the outputs against the lecturer's beats.example.json schema.

## 3. Compare both versions

Create a structured comparative analysis containing:

| Measurement | Version A | Version B |
|-------------|-----------|-----------|
| Creator | Livnat | Liat |
| Requested BPM | 108 | 120 |
| Measured BPM | Actual result | Actual result |
| Duration | Actual result | Actual result |
| Detected beats | Actual result | Actual result |
| Beat stability | Actual result | Actual result |
| Quantization error | Actual result | Actual result |
| Compliance with 30–60 second requirement | Result | Result |
| Technical suitability for editing | Result | Result |

Only include measurements obtained from actual analysis.

Explain how the requested BPM relates to the measured BPM.

Clearly distinguish the single intentionally changed prompt parameter from other differences that may naturally occur during AI music generation.

## 4. Verify lecturer requirements

Evaluate both songs against all applicable lecturer requirements.

In particular:

- Song duration between 30 and 60 seconds.
- Original song.
- Clear, measurable beat.
- Lyrics containing 8–12 lines.
- Maximum 7 words per line.
- Verse, chorus and ending.
- A controlled two-version musical experiment.
- An authentic human lyric modification.

Do not assume lyrics or human modifications are verified if the supporting evidence is missing.

Report any compliance issues and propose practical corrections without changing the original recordings.

## 5. Technical recommendation and human approval

Recommend the stronger song for the final music video, based on measurable characteristics and technical suitability.

Prepare a concise human listening checklist covering:

- Clarity of the Hebrew lyrics.
- Vocal quality.
- Humor and personality.
- Musical energy.
- Suitability for the planned animated video.
- Audible beat consistency.

Present the recommendation to Liat for final approval.

Do not fabricate human listening results.

Do not permanently designate the final production track before human approval.

## 6. Prepare the production handoff

After the selected version is approved:

- Preserve both original source files.
- Prepare the selected local production track as song.mp3.
- Generate the final beats.json.
- Generate artifacts/beats.png.
- Generate artifacts/beat-analysis.json.
- Prepare a local production click-track for optional listening verification.
- Record actual duration and measured BPM.
- Prepare the audio data required for the subsequent storyboard and timeline construction.

## 7. Documentation

Update:

- README.md
- TASKS.md
- REQUIREMENTS.md
- PROMPTS.md
- ai-usage.md
- COLLABORATION.md
- style.md

Create a dedicated music-experiment.md report.

Also generate a comparative visual chart showing the measured characteristics of both versions.

Accurately document Livnat's original songwriting contribution and Liat's production and analysis contribution.

## 8. Security and GitHub

The repository is public.

Do not upload the original MP3 files or other restricted audio artifacts unless public redistribution is explicitly authorized.

Do not download additional music from external sources. Work only with the audio files already provided in the local project directory.

Publish only approved code, documentation and permissible analysis evidence.

Preserve all existing Git history.

Do not overwrite Livnat's independent contributions.

If the local repository is behind remote main, safely inspect and synchronize it without discarding uncommitted work.

## 9. Autonomous execution

Perform all technical work independently.

Reuse the existing Phase 2A pipeline rather than rebuilding it.

Run the relevant automated tests and verify the actual production results.

If environment restrictions prevent FFmpeg, Python or uv execution, prepare a validated PowerShell script for normal Windows PowerShell.

Do not invent any measurements, listening approvals or publication results.

Pause only at the required final human song-selection checkpoint.

## Final report

Provide:

1. Identified audio files.
2. Actual measurements for both versions.
3. Comparative analysis and visualizations.
4. Lecturer compliance assessment.
5. Technical recommendation.
6. Remaining human approvals.
7. Files generated.
8. Test results.
9. GitHub status.
10. Readiness for Phase 3.

Do not begin final storyboard construction or video rendering until the production song has been selected.

## Request 12

# HW5 – Phase 2B: Final Song Approval and Production Handoff

Continue the existing project:

JUST ONE MORE PROMPT – לבנת וליאת נגד הטוקנים

Group identifier: LIATLVNT

Repository:
https://github.com/liatkaf/HW5-Beat-Synced-Video

## 1. Final song approval

I approve Version B, created by Liat, as the final production song.

Verified measurements:

- Requested BPM: 120
- Measured BPM: 119.0876
- Duration: 42.421 seconds
- Detected supported beats: 80
- Supported beat coverage: 95.24%
- Maximum frame quantization error: 16.67 ms

Record the genuine human approval of Version B and the technical recommendation supporting this selection.

Do not claim additional listening tests or observations that have not been provided.

## 2. Human lyric modification

I personally and manually corrected the word PROMTIM to PROMPTIM before generating Version B.

This was a spelling correction that preserved the original meaning of the lyric.

Record this as an authentic human lyric modification.

The main experimental variable was the requested BPM, changed from 108 to 120.

Transparently document the spelling correction as an additional difference between the two versions.

Do not describe the experiment as perfectly single-variable controlled.

## 3. Final production artifacts

Complete the production audio preparation:

- Preserve both original recordings unchanged.
- Prepare an exact local copy of Version B named song.mp3.
- Generate the final production beats.json.
- Generate artifacts/beats.png.
- Generate artifacts/beat-analysis.json.
- Prepare the production click-track for listening verification.
- Preserve the verified final lyrics.
- Identify the actual verse, chorus and ending structure.

Prepare all audio information required for the subsequent storyboard, subtitle synchronization and video timeline.

Do not fabricate unverified lyric or section timestamps.

## 4. Documentation

Update:

- README.md
- TASKS.md
- REQUIREMENTS.md
- PROMPTS.md
- ai-usage.md
- COLLABORATION.md
- style.md
- music-experiment.md

Document:

- The actual comparison between both song versions.
- The requested BPM versus measured BPM.
- The reasoning behind choosing Version B.
- The confirmed human lyric modification.
- The controlled experiment and its limitations.
- Livnat's original songwriting and initial music production.
- Liat's final music production, selection and technical development.

## 5. Validation and GitHub

- Rerun the relevant automated tests.
- Verify all production artifacts.
- Preserve the lecturer's original scripts and existing Git history.
- Safely synchronize the local repository with remote main.
- Audit and publish eligible code, documentation and analysis evidence.
- Do not upload restricted MP3 files or other unauthorized media to the public repository.
- Preserve Livnat's independent branch and contributions.
- Verify the published commit and repository synchronization.

If sandbox restrictions prevent execution, create a validated PowerShell script compatible with Windows PowerShell 5.1.

## 6. Autonomous execution

Complete all feasible tasks independently without unnecessary questions.

Do not repeat completed work or invent evidence.

Provide a concise completion report containing:

1. Approved production song.
2. Verified final measurements.
3. Human modification documentation.
4. Generated production artifacts.
5. Test results.
6. GitHub status.
7. Remaining limitations.
8. Readiness for Phase 3.

Complete Phase 2B and stop.

Do not begin storyboard construction, media acquisition or video rendering until the next phase is authorized.

## Phase 3 request (2027-01-01)

# HW5 – Phase 3: Creative Direction, Character Design, Storyboard and Beat-Synchronized Timeline

## 1. Role and project context

Act as our autonomous Creative Director, Animation Designer, Storyboard Artist, Video Production Engineer and Quality Assurance Lead.

This is Homework 5 in the Generative AI and Technology Management course at Bar-Ilan University, taught by Dr. Yoram Segal.

Project title:

**JUST ONE MORE PROMPT – לבנת וליאת נגד הטוקנים**

Students: Liat and Livnat.

Group identifier: LIATLVNT.

Project directory:
[local project directory]

Public GitHub repository:
https://github.com/liatkaf/HW5-Beat-Synced-Video

Phase 1 and Phase 2 have been completed.

Liat is responsible for creative direction, technical development, visual production, video editing, animation, validation and documentation using ChatGPT and Codex.

Livnat contributed the original lyrics and first song version, and assists with media research, licensing documentation and independent creative review.

Do not wait for Livnat before completing tasks that can be performed independently.

## 2. Verified production foundation

Phase 2B was completed and published at commit:

aa353d1118b3b49a716de947c434739bf5533fe6

The local main branch has been synchronized with the remote repository.

The approved production song is Version B, created by Liat using Suno.

Verified production measurements:

- Requested BPM: 120.
- Measured BPM: 119.0876.
- Song duration: 42.421 seconds.
- Supported beats: 80.
- Supported beat coverage: 95.24%.
- Maximum frame quantization error: 16.67 ms.
- Production audio: song.mp3.
- Production beat data: beats.json.
- Final verified Hebrew lyrics: lyrics.txt.

Preserve all existing music, analysis results, source files, documentation and Git history.

Do not regenerate or modify the approved song.

## 3. Lecturer compliance

Review the original lecture materials, starter kit, timeline.example.json, sources.csv, beats.example.json and check_project.py.

The final project must comply with the lecturer's actual requirements, including:

- A 30–60 second video.
- The original song as the leading track.
- At least eight qualifying distinct video clips.
- Complete source, creator, license and approval documentation.
- Beat-synchronized cuts.
- Faster visual pacing during the chorus.
- At least one special transition.
- At least one visual overlay.
- Synchronized Hebrew subtitles.
- An animated opening title.
- A JSON-driven editing pipeline.
- Reproducibility through one command.
- A later demonstration of replacing one clip through JSON only.

Respect the stricter 1.5-frame synchronization tolerance identified in the original lecturer checker.

Our internal target is a maximum deviation of one frame.

Do not modify or bypass the lecturer's validation scripts.

## 4. Creative concept

Create an original, humorous and cinematic animated music video about two university students navigating their Generative AI course.

The narrative should be based on our actual selected Hebrew song, describing:

- Wednesday classes at 15:00.
- Discovering new AI applications.
- Long and complicated assignments.
- AI hallucinations.
- Endless prompts.
- Technical errors.
- Frustration and exhaustion.
- Running out of tokens.
- Approaching deadlines.
- The determination to keep trying.

The comedy should be exaggerated, relatable, self-deprecating and respectful.

The film must tell a coherent story rather than simply display random clips synchronized to music.

Use the actual sung lyrics as the narrative foundation.

## 5. Mandatory unified visual style

The entire video must look like one coherent animated short film created by the same animation team.

Creative direction:

**Cinematic 3D Comedy**

Use:

- Original stylized 3D animated characters.
- Rounded, slightly exaggerated facial features.
- Large, expressive eyes.
- Strong comedic facial expressions.
- Soft matte materials.
- Cinematic lighting.
- Consistent rendering quality.
- Carefully composed camera angles.
- A modern university study environment.
- A playful, professional visual identity.

The style should balance humor, cinematic storytelling and visual sophistication.

Do not mix unrelated primary visual styles such as:

- Photorealistic scenes.
- Flat vector illustrations.
- Anime.
- Unrelated cartoon aesthetics.
- Inconsistent character designs.

Do not imitate a specific animation studio, recognizable copyrighted character or existing film.

Do not recreate visually indistinguishable proprietary AI software interfaces. Build original fictional interfaces instead.

## 6. Mandatory character design

Create two original stylized animated characters representing Liat and Livnat.

### Liat

- Young adult female university student.
- Light-colored hair.
- Blue eyes.
- No head covering.
- Expressive and exaggerated comedic facial reactions.
- Suggested outfit: a modern casual purple top.
- Comedic personality: visibly frustrated, dramatic reactions, occasionally holding her head in disbelief.

### Livnat

- Young adult female university student.
- Blonde hair.
- Green eyes.
- Religious Jewish woman wearing a partial fabric head covering.
- Her blonde hair must remain visible.
- Respectful, modest and modern university attire.
- Suggested outfit: a cream-colored top.
- Comedic personality: initially composed, determined and typing rapidly as the situation escalates.

The physical characteristics provided for each character are mandatory.

The suggested outfits and comedic personalities are provisional creative decisions and should be presented for approval.

### Character consistency

Maintain the same:

- Facial features.
- Eye colors.
- Hair colors and hairstyles.
- Body proportions.
- Clothing.
- Head covering.
- Animation style.

The two characters must remain recognizable throughout every scene, even without name captions.

Livnat's partial head covering must remain consistent.

Do not use personal reference photographs unless separately provided and approved.

Create one professional side-by-side character reference sheet showing both characters.

Include a limited set of consistent expressions:

- Excitement.
- Confusion.
- Frustration.
- Exhaustion.
- Determination.

All future visuals must follow this reference sheet.

## 7. Unified color palette and environment

Use the following approved visual color direction:

- Deep navy: #20283E.
- Warm cream: #E5DAC9.
- Warm amber: #E4AE62.
- Muted purple: #8274B8.
- Red accents: #DD6268.

Use these colors consistently in the characters' clothing, study environment, lighting, subtitles, animations and fictional computer interfaces.

Maintain recurring visual environments:

- University classroom.
- Study desks.
- Laptops.
- Fictional AI interfaces.
- Notebooks and coffee cups.
- Academic assignment materials.

Use a coherent art direction when changing camera angles or moving between environments.

Avoid introducing unrelated visual worlds.

## 8. Visual progression and emotional storytelling

Develop the film using a clear emotional progression.

### Opening – enthusiasm

The students arrive at class motivated and enthusiastic.

Use:

- Warm amber lighting.
- Cheerful expressions.
- A clean study environment.
- Calm and playful camera movement.

### Development – confusion

New applications, assignments and prompts begin to accumulate.

Use:

- Increasing visual complexity.
- Fictional AI windows.
- Confused facial expressions.
- A gradual shift toward cooler lighting.

### Chorus – technological chaos

The situation becomes increasingly absurd.

Use:

- Faster beat-synchronized cuts.
- Split-screen reactions.
- Animated error messages.
- Floating prompt windows.
- Reducing token meter.
- Exaggerated comedic movement.

### Climax – deadline pressure

Show increasing frustration and exhaustion.

Use:

- Red accents.
- A fictional deadline countdown.
- Rapid typing.
- Dramatic facial expressions.
- A controlled increase in visual intensity.

### Ending – one more prompt

Create a humorous visual payoff that reflects the actual final lyric.

Return to a warmer emotional tone where appropriate.

The ending should be memorable rather than simply fading to black without narrative resolution.

## 9. Required distinctive creative features

### A. Animated opening title

Title:

JUST ONE MORE PROMPT

Subtitle:

לבנת וליאת נגד הטוקנים

Design a cinematic title animation with:

- Beat-synchronized entrance.
- Readable hold.
- Defined exit animation.

The entrance should last no longer than one musical beat.

### B. Split screen

Show Liat and Livnat reacting differently to the same fictional technological problem.

For example:

- Liat dramatically holds her head in disbelief.
- Livnat continues typing with exaggerated concentration.

Use the same characters, lighting and interface design.

### C. Animated token meter

Create a recurring fictional token meter.

The meter should gradually decrease as the narrative progresses.

Use coordinated animation, color changes and character reactions.

The meter must be a fictional storytelling element and must not be presented as actual measured AI token usage.

### D. Fictional AI errors

Design original, funny computer error messages that support the lyrics.

Avoid copying real proprietary interfaces.

### E. Special transition

Create a meaningful transition from optimism to technological chaos.

Choose a visual transition that fits the unified design language and musical structure.

Ensure the transition does not change the overall duration or introduce synchronization drift.

### F. Chorus acceleration

Use shorter visual segments and faster cuts during the chorus.

The acceleration must be based on actual musical structure and supported beat timestamps.

### G. Hebrew subtitles

Create a consistent Hebrew subtitle design with:

- Correct right-to-left presentation.
- Legible Hebrew font.
- Correct punctuation.
- Sufficient contrast.
- Accurate timing according to the sung lyrics.

Subtitles must not cover important character expressions or the token meter.

### H. Closing visual payoff

Design a humorous final scene connected to the students' last attempt to finish the assignment.

## 10. Production timing verification

Inspect song.mp3, beats.json, the production analysis report and the actual final lyrics.

Determine the actual sung timing of:

- Verse.
- Chorus.
- Ending.
- Individual lyric lines.

Use local audio analysis and transcription capabilities where available.

Review the four unsupported beat positions.

Whenever possible, avoid assigning cuts to unsupported beats.

If an unsupported position must be used, establish supporting evidence or obtain appropriate human verification.

Do not represent estimated or interpolated positions as confirmed measurements.

Prepare a concise human listening-validation procedure for any remaining uncertain timings.

Do not invent actual listening observations.

## 11. Detailed storyboard

Create a complete beat-synchronized storyboard for the 42.421-second selected song.

Plan at least eight qualifying distinct video clips, with a coherent narrative progression.

Use a suitable mix of:

- Establishing shots.
- Medium shots.
- Close-ups.
- Reaction shots.
- Detail shots.
- Split-screen compositions.
- Purposeful visual inserts.

For every planned shot, document:

- Scene ID.
- Associated lyric line.
- Start time.
- End time.
- Duration.
- Start and end frame.
- Relevant beat indices.
- Visual description.
- Characters.
- Camera composition.
- Character expressions.
- Emotional purpose.
- Animation.
- Overlay or transition.
- Proposed media source.
- Licensing status.
- Timing confidence.

Use longer visual segments during the verse and faster visual cuts during the chorus.

Evaluate the complete sequence for visual consistency.

Do not construct the storyboard as a random assortment of unrelated footage.

## 12. Media research and licensing

Research suitable visual media candidates.

Prioritize assets that can be integrated into the approved cinematic 3D comedy art direction.

Where permitted, use original animated visual content, authorized generated assets, student-created footage or properly licensed stock footage.

Review the lecturer's actual permitted source categories.

Do not assume that AI-generated assets automatically qualify toward the required minimum of eight licensed video clips.

Do not count static images as qualifying video clips.

For every proposed clip record:

- Unique clip ID.
- Source URL or actual original creation provenance.
- Creator.
- License or documented usage permission.
- Relevant restrictions.
- Associated storyboard scene.
- Required source duration.
- Proposed use.
- Approval status.

If external licensed footage has a different visual appearance, integrate it intentionally through:

- Fictional computer screen compositions.
- Consistent color grading.
- Purposeful visual inserts.
- Unified graphical framing.

Maintain the primary animated visual language.

Do not download or acquire external clips before the required human shot-list and source approval.

Do not fabricate media links, authorship, licenses or approvals.

## 13. Technical timeline architecture

Prepare a proposed timeline compatible with the lecturer's original timeline.example.json schema.

Use timeline.json as the single source of truth for the subsequent video editing pipeline.

Recommended production specifications:

- Resolution: 1920 × 1080.
- Aspect ratio: 16:9.
- Frame rate: 30 fps.
- Video codec: H.264.
- Audio codec: AAC.
- Output container: MP4.

Verify compatibility with the original lecturer checker.

The timeline must support:

- Absolute timestamps and frame positions.
- Beat-aligned cuts.
- Accurate duration.
- Muted source video audio.
- Special transitions.
- Multiple visual layers.
- Split-screen.
- Animated title.
- Token meter.
- Hebrew subtitles.
- Replacing individual clips without modifying rendering code.

Calculate timing from the original audio reference rather than accumulating rounded segment durations.

Do not render the final video during Phase 3.

## 14. Deliverables before the approval checkpoint

Prepare:

- brief.md
- character-design.md
- visual-direction.md
- storyboard.md
- shotlist.json
- media-candidates.md
- timeline-proposal.json

Also create genuine visual planning artifacts:

- A unified visual reference board.
- A side-by-side character reference sheet.
- A storyboard contact sheet.
- A preliminary timeline visualization.

Use available authorized image-generation or visual-production capabilities when appropriate.

If the environment cannot produce genuine visual reference images, report the limitation and provide a complete, consistent visual specification. Do not present unrelated stock images as completed character designs or claim that professional animation assets exist when they do not.

Update:

- README.md
- TASKS.md
- REQUIREMENTS.md
- PROMPTS.md
- ai-usage.md
- COLLABORATION.md

Preserve all previous work.

## 15. Human approval checkpoint

Present one consolidated approval package containing:

1. Character reference sheet.
2. Unified visual style.
3. Complete proposed storyboard.
4. Proposed shot list.
5. Media candidates and licensing information.
6. Proposed timing and synchronization.
7. Any outstanding listening or lyric-timing checks.

Pause before acquiring external footage or producing final scenes.

Request approval only for the necessary creative and lecturer-mandated decisions.

After receiving approval, continue the same Phase 3 plan:

- Acquire only approved and authorized media.
- Complete sources.csv.
- Verify at least eight qualifying distinct clips.
- Verify actual clip durations and integrity.
- Finalize timeline.json.
- Generate timeline.png.
- Validate planned beat synchronization.
- Prepare the project for Phase 4.

Do not fabricate human approval.

## 16. GitHub and security

The repository is public.

Preserve existing Git history and Livnat's contributions.

Do not overwrite her independent branch.

Do not upload:

- Restricted source MP3 files.
- Lecturer-provided practice media.
- Original downloaded video clips.
- Unauthorized generated media.
- Personal photographs.
- Credentials or API keys.
- Unrelated private information.

Audit all eligible files before publication.

Publish only approved documentation, permitted visual evidence, source metadata and code.

Verify actual publication results.

## 17. Autonomous execution

Perform all feasible creative and technical tasks independently.

Do not delegate routine work to the student.

Make reasonable design decisions within the approved creative direction.

Do not ask unnecessary questions.

Run relevant validations and preserve accurate evidence.

If the Codex sandbox blocks an essential local operation, prepare a safe and validated PowerShell 5.1 script.

Avoid unnecessary token consumption and repeated operations.

Maintain a clear distinction between completed work, proposed work and blocked work.

## 18. Final report

Provide:

1. Creative direction summary.
2. Character reference sheet.
3. Visual reference board.
4. Detailed storyboard.
5. Shot list.
6. Media candidates and licensing assessment.
7. Preliminary timeline.
8. Beat synchronization analysis.
9. Pending human approvals.
10. Files created or modified.
11. GitHub status.
12. Remaining limitations.
13. Readiness for Phase 4.

Stop at the consolidated human approval checkpoint.

Do not begin final video rendering or Phase 4 without authorization.

## Phase 3 image generation prompts (2027-01-01)

Built-in ImageGen. Three requests; the latter two used the actual character sheet as the sole visual reference. The generated planning assets are local pending approval. No personal photographs or source clips were used.

### Character reference sheet

Use case: stylized-concept. Create a PROFESSIONAL CHARACTER MODEL SHEET for an ORIGINAL cinematic stylized 3D comedy animated short. Landscape, clean creamy #E5DAC9 design board with deep navy #20283E type, crisp editorial layout. Two distinct young adult female university student characters, same cohesive soft matte rendered 3D style, rounded slightly exaggerated features and large expressive eyes. LEFT labeled LIAT: light golden-blonde/light-colored loose shoulder-length hair, striking BLUE eyes, NO head covering, modern muted purple #8274B8 long-sleeved casual top, navy trousers, expressive dramatic personality. RIGHT labeled LIVNAT: blonde hair visibly peeking out at sides and front, striking GREEN eyes, respectful partial fabric head covering in warm cream and amber, not a fully enclosing hijab, modest modern cream long-sleeved top, navy skirt or trousers, composed determined personality. Both young adult students with distinct recognizable faces, similar stylized proportions, no real-world likeness or brand. Top row: side-by-side full-body standing model views with simple neutral expressions, large clear eye colors; under each, five smaller consistent face busts labelled EXCITED, CONFUSED, FRUSTRATED, EXHAUSTED, DETERMINED. Each expression uses identical face, hair, clothes and Livnat's same head covering. Clean studio soft cinematic light. Warm amber #E4AE62, muted purple, cream, navy, tiny red #DD6268. Original visual design, no imitation of any animation studio or character, no personal photos. Professional animation reference, not a final movie scene. Strong readability and consistent identity. Do not add extraneous characters.

### Visual reference board

Use case: stylized-concept. Using supplied character model sheet as strict identity reference, create a coherent original cinematic 3D comedy ART DIRECTION reference board, landscape. Four polished concept frames of the same modern university study world: sunny amber classroom with Liat (light golden hair, blue eyes, no covering, purple top) and Livnat (blonde hair visible, green eyes, same partial cream amber fabric head covering, cream top, navy skirt); clean pair of study desks with laptops, notebooks and coffee; cool navy late-day chaotic version of the same desks, original fictional floating computer windows and a small red token meter; warm closing desk scene where both characters resolve together to keep trying. Show restrained design elements in a neat bottom strip: original fictional AI interface card 'PROMPT LAB', error 'THINKING... STILL', token meter with five blocks, palette exact #20283E #E5DAC9 #E4AE62 #8274B8 #DD6268. Original stylized 3D characters, expressive eyes, rounded features, soft matte materials, sophisticated cinematic lighting, same costumes and head covering as reference. No identifiable proprietary app, no other animation studio imitation, no personal photos. This is concept planning, not finished video footage. Professional legible editorial board, 4 landscape vignettes and palette.

### Storyboard contact sheet

Use case: illustration-story. Use supplied exact character model sheet as identity reference. Generate a professional 16-panel storyboard contact sheet for the original cinematic 3D comedy music video, 4 columns by 4 rows, exactly 16 clearly separated wide panels numbered 01 through 16 in reading order using tiny consistent labels. Same stylized original 3D characters and same university classroom/study desks throughout: Liat light blonde hair and BLUE eyes, no covering, purple top; Livnat blonde hair visible, GREEN eyes, cream top and same cream/amber partial fabric head covering and navy skirt. Palette deep navy, warm cream, amber, muted purple, red accents, soft matte materials. 01 warm classroom arrival clock at 3; 02 assignment stack grows; 03 Liat whispers in disbelief; 04 absurd fictional AI window emits nonsensical objects; 05 both stunned frozen in cool light; 06 split-screen Liat holds head while Livnat types calmly; 07 two desks with matching screens; 08 both pour effort into work; 09 polished document glows; 10 fictional prompt windows flood desk; 11 coffee cup island amidst floating prompt cards; 12 screen flickers with invented red warning; 13 both react split-screen; 14 close detail frozen cursor and red token meter; 15 deadline countdown, rapid typing; 16 warmly lit mutual hopeful look and one last prompt with coin-like token. Each panel different camera framing, coherent narrative order, original interface without brand logos. No long text apart from panel numbers, no copyrighted characters or personal photos. Planning thumbnails, no final scene assets, clean contact-sheet layout.
## 2027-01-01 — Phase 3 approval and Phase 4 production request

PROCEED WITH PHASE 3 APPROVAL AND PHASE 4 PRODUCTION

Project: LIATLVNT
Repository: liatkaf/HW5-Beat-Synced-Video
Working directory: [local project root ? workstation path redacted]

I approve the existing character designs, Cinematic 3D
Comedy visual identity, color palette, creative concept
and 16-shot storyboard, subject to the corrections below.

Continue from the existing Phase 3 checkpoint.
Do not restart earlier phases or regenerate approved music.

1. VISUAL CONSISTENCY

Preserve the approved character reference sheet.

Liat:
- Light blonde wavy hair.
- Blue eyes.
- Purple top.
- No head covering.
- Expressive comedic reactions.

Livnat:
- Blonde hair.
- Green eyes.
- Consistent partial fabric head covering.
- Modest cream outfit and navy skirt.
- Focused and determined personality.

Keep both characters recognizable in every scene.
Preserve the recurring university environment.

Maintain the approved cinematic 3D visual language.
Do not introduce unrelated illustration styles.

2. PRODUCTION VISUALS

The storyboard panels are low-resolution planning
references, not production-ready assets.

Produce clean, high-resolution scene assets with
meaningful motion wherever supported by the available tools.

Use the approved character reference as the identity anchor.
Avoid facial drift, changing eye colors, inconsistent
head coverings, distorted hands and generated gibberish.

Do not simply upscale the storyboard crops or create
a static slideshow and describe it as 3D animation.

If genuine character animation is unavailable, use
high-quality original scene assets with layered motion,
camera movement, animated interfaces and compositing.

Clearly document the actual production method.

3. MEDIA AND LICENSING

Preserve the lecturer's minimum requirement of eight
distinct qualifying video clips.

Verify each candidate's actual media type, creator,
license, duration and suitability.

Specifically investigate stock-01, whose URL uses
a /photo/ path despite the reported video metadata.

Replace unsuitable candidates with matching licensed
video sources.

Do not count still images, storyboard panels, uncreated
assets or duplicate clips as distinct qualifying footage.

Do not assume AI-generated animation or small screen
inserts qualify unless this interpretation is confirmed.

Present one consolidated licensing approval checkpoint
for the actual source pages before acquisition.
Never invent human approvals.

After approval, acquire only the needed footage and
complete sources.csv accurately.

Integrate stock footage into the cinematic visual world.
Prefer meaningful fictional screen compositions over
unrelated photorealistic interruptions.

4. AUDIO AND TIMELINE

Preserve the approved original Version B song.

Baseline:
- Duration: 42.421 seconds
- Measured BPM: 119.0876
- Supported beats: 80
- Target: 1920x1080, 30 FPS

Establish the real sung lyric and section boundaries
using available local audio-analysis or transcription tools.

Use the actual supplied audio and approved lyrics.
Do not invent timestamps.

If automated alignment cannot be verified, prepare
one efficient human listening review rather than
requiring manual editing.

Finalize timeline.json based on verified timing.

Keep interior cuts within one frame of supported beats.
Maintain faster cutting during the actual chorus.
Avoid all unsupported beat positions.

5. CREATIVE CORRECTIONS

Preserve the humorous AI hallucination sequence,
assignment mountain, split-screen reactions,
prompt flood and deadline sequence.

Implement exactly five fictional token-meter blocks.
Maintain a consistent depletion sequence and final
symbolic one-token refill.

Use warmer lighting at the beginning, cooler
navy/purple lighting during escalating frustration,
restrained red warnings and a warm humorous ending.

Use fictional AI interfaces, not real proprietary
interface replicas.

6. FFMPEG EDITING

Create a reproducible, one-command editing pipeline.

Produce rough.mp4 first and verify timing.

Then implement:
- Beat-synchronized special transition.
- Overlay with beat-aligned entrance and exit.
- Accurate Hebrew subtitles using lyrics.srt.
- Animated bilingual opening title:

JUST ONE MORE PROMPT
לבנת וליאת נגד הטוקנים

- Controlled camera and object motion.
- The final humorous Enter-key payoff.

Mute all source footage audio.
The approved song must remain the sole leading track.

Produce a complete first-cut final.mp4.

7. VALIDATION AND HANDOFF

Preserve the lecturer's original validation scripts.

Run available automated tests, FFprobe inspection
and the original check_project.py.

Capture genuine visual evidence of the rendered
video, subtitles, title animation and layers.

Update TASKS.md, PROMPTS.md, README.md, timeline
documentation and AI usage records with actual results.

Create a persistent production checkpoint so work can
resume safely if the Codex quota is exhausted.

Do not fabricate footage, licenses, tests, evidence
or human review.

Execute autonomously wherever possible.
Do not ask unnecessary implementation questions.
Pause only for genuinely required human approvals.

Do not publish unapproved media or submit to Moodle.

End with a concise production report, actual remaining
blockers and the command to open the completed video.

## 2027-01-01 ? Permanent development documentation and release policy

ADDITIONAL PERMANENT DOCUMENTATION REQUIREMENT

The public GitHub repository must demonstrate the entire
creative, analytical and technical development process,
not merely the final video.

Preserve and publish all approved, publication-safe
project documentation and original visual planning assets,
including the complete Phase 3 review package.

Include character designs, visual reference boards,
all 16 storyboard panels, a portable review page,
timeline visualizations, alternative concepts,
decision rationales, creative feedback, technical
experiments, prompts, validation evidence and lessons learned.

Organize these materials logically and provide an indexed,
visually engaging README with working relative links.

Preserve project history through meaningful Git commits.
Document both students' actual contributions accurately.

At every completed phase, audit and publish all eligible
new deliverables without waiting until the final submission.

Exclude credentials, personal information, restricted
lecturer materials, downloaded raw stock footage and
any media without established public publication rights.

Verify successful publication and public accessibility.
Never claim that unpublished files are available on GitHub.

Apply this requirement throughout all remaining phases.

## Supplement ? Phase 3 review page request

Present the existing Phase 3 approval package for review.

Create a single local HTML review page containing:

1. The actual Liat and Livnat character reference sheet.
2. The actual unified visual reference board.
3. All 16 storyboard panels with their descriptions.
4. The preliminary timeline visualization.
5. All eight proposed stock-video source links,
   licenses and planned scene assignments.
6. Remaining lyric-timing and listening checks.

Use the existing generated assets.
Do not regenerate them.

Open the review page in my browser or provide
the exact PowerShell command to open it.

Do not download media, render the final film,
publish files or continue beyond the approval checkpoint.

## Supplement ? Phase 3 portable review export request

Export the existing Phase 3 creative review package for
external review in ChatGPT.

Source:
[local project root ? workstation path redacted]\artifacts\phase3-planning\review.html

Perform the following autonomously:

1. Extract all original visual assets referenced in the review page.
2. Include both character designs.
3. Include the unified visual reference board.
4. Include all 16 individual storyboard panels.
5. Include the complete storyboard contact sheet.
6. Include the timeline visualization.
7. Include the shot list and media candidates with their
   source URLs and licenses.
8. Capture full-page and section screenshots of the review
   page, using Playwright if available.
9. Preserve original image resolution and quality.
10. Package all these materials into a single ZIP file:

[local project root ? workstation path redacted]\Phase3-Review.zip

Verify that the ZIP contains all requested available materials
and that the files open correctly.

Do not regenerate images, modify existing assets, download
new footage, publish to GitHub, or start Phase 4.
Exclude audio files, credentials and unrelated project files.

Open the ZIP file's containing folder when finished.

Execute autonomously without asking questions.
Report any missing items at the end.

## Supplement ? Phase 4 initial ImageGen production scene prompts

The three requests referenced the approved character reference and unified visual board, in that order. The still images remain local and are not included in this release. They are original production scene frames, not animated footage.

### S03

Create ONE brand-new high-resolution widescreen 16:9 landscape cinematic 3D animation scene frame for shot S03 in the original student musical comedy JUST ONE MORE PROMPT. Use the first image only as the exact character identity and wardrobe anchor and the second as the classroom material, lighting and visual-style anchor; do not copy its layout, collage, type, logos or overlay elements. In a modern university study classroom, close medium shot Liat foreground left-center in purple sweater, light blonde wavy shoulder-length hair, clear bright blue eyes, gold hoop earrings, no head covering, expression of comic disbelief, eyebrows lifted and one hand resting naturally by temple. Livnat sits at the neighboring desk in soft focus to the right, green eyes, cream modest sweater, coordinated warm amber partial fabric head covering with blonde hair visible, navy skirt. Both have exactly the same original stylized rounded facial identity and proportions as first sheet. Liat leans toward an unbranded navy laptop as if quietly whispering; notebooks, warm cream coffee cup, wooden desk, warm afternoon amber light from classroom window with muted navy/purple accents. Realistic soft matte stylized 3D cinematic rendering and careful lighting, flattering and respectful exaggerated expression. Strong composition with safe bottom subtitle space and top-right clear overlay space, subtle depth of field; no written words, no logos, no watermarks, no panel borders, no token meter or screen text baked in. Anatomically plausible hands, preserve approved hair and eye colors. Single clean production scene, no image collage. This is a newly composed shot, not a crop or upscale of storyboard. 1920x1080 or highest available native widescreen resolution.

### S08

Create one original single widescreen 16:9 landscape production scene for shot S08 in JUST ONE MORE PROMPT, using first reference sheet as precise character identity/wardrobe anchor, second for the same recurring university room and cinematic stylized 3D matte style. Liat: light blonde wavy shoulder-length hair, blue eyes, purple top, gold hoops, no head covering, navy pants. Livnat: blonde visible hair, green eyes, partial amber fabric head covering with same scarf shape as approved sheet, cream modest sweater, navy skirt. Match rounded faces, body proportions and hair. Overhead angled wide desk two-shot in cool navy/purple evening lighting with a warm amber desk lamp. Liat and Livnat work together furiously, neatly arranged notebook, coffee cups, laptops, scattered cream paper cards, pencils, both determined, Liat expressive, Livnat composed. Space above desk for animated task cards in postproduction. Preserve clear faces and hands with plausible anatomy. No text, no token meter, no interface art baked in. Original rendered single frame, not a panel or collage, full available native widescreen resolution, professional lighting composition, smooth matte materials, clean negative space, no generated typography or watermarks, no branded UI. New composition, not crop or upscale of planning sheet.

### S16

Create one original single widescreen 16:9 landscape production scene for shot S16 in JUST ONE MORE PROMPT, using first reference sheet as precise character identity/wardrobe anchor, second for the same recurring university room and cinematic stylized 3D matte style. Liat: light blonde wavy shoulder-length hair, blue eyes, purple top, gold hoops, no head covering, navy pants. Livnat: blonde visible hair, green eyes, partial amber fabric head covering with same scarf shape as approved sheet, cream modest sweater, navy skirt. Match rounded faces, body proportions and hair. Warm final payoff. A medium close two-shot of Liat on the left and Livnat on the right sitting at adjacent university desks leaned together, smiling with affection and renewed determination. Both hands visible naturally, one finger each near the Enter key on a single centered unbranded navy laptop in the foreground, like a collaborative last attempt, natural anatomically plausible hands. Leave top right empty for animated icon and bottom clear for subtitles. Warm golden sunset and cream highlights, muted purple and navy recurring notebooks, coffee cups and windows. Joyful comic resolution, no text or meter. Original rendered single frame, not a panel or collage, full available native widescreen resolution, professional lighting composition, smooth matte materials, clean negative space, no generated typography or watermarks, no branded UI. New composition, not crop or upscale of planning sheet.

## 2027-01-01 ? Phase 4 resumed review and alignment attempt

Continue Phase 4 from the saved production checkpoint.

1. Prepare a concise approval table containing all eight
   revised video candidates, including preview images,
   direct source links, creators, licenses, durations
   and planned scene assignments.

2. Clearly identify the two replaced candidates and
   explain why they were replaced.

3. Create Phase4-Review.zip containing:
   - All three new production scene assets.
   - Updated media candidates and license documentation.
   - Updated storyboard, if modified.
   - Current production checkpoint.
   - Actual validation results.

4. Attempt automated Hebrew lyric alignment using the
   supplied local song and the approved lyrics.

   Use available local transcription and audio-analysis
   tools. Do not invent sung timestamps.

   Prepare a prefilled interactive listening review
   so the student only needs to confirm or correct
   the detected timestamps.

5. Resolve FFmpeg accessibility using the existing
   Windows installation. Do not reinstall unnecessarily.

6. Publish all previously approved and publication-safe
   Phase 3 planning materials to the public repository,
   including the character references, full storyboard,
   visual reference board, portable review page,
   timeline proposal, decision records and prompt history.

   Preserve meaningful Git history and verify remote
   publication. Exclude restricted source media and
   unapproved assets.

7. Continue all independent production and technical
   tasks that do not require pending source approval.

Do not acquire footage before the required human approval.
Do not fabricate license approvals or listening results.

Execute autonomously and consolidate the remaining
approval requirements into one checkpoint.

Open the folder containing Phase4-Review.zip when finished.

## 2027-01-01 — Phase 4 drive migration and completion request

RESUME EXISTING LIATLVNT PROJECT — DO NOT START OVER

Project: JUST ONE MORE PROMPT
Group: LIATLVNT
Students: Liat and Livnat
Repository: https://github.com/liatkaf/HW5-Beat-Synced-Video

New working directory:
[redacted new workstation path]

Previous working directory:
[redacted previous workstation path]

The entire existing project was copied to drive D
because drive C ran out of disk space.

This is a continuation of Phase 4, not a new project.

Read AGENTS.md, README.md, PRD.md, TASKS.md,
REQUIREMENTS.md, PROMPTS.md, COLLABORATION.md,
the latest production checkpoint and existing scripts.

Recover the full project context from these files.

LAST VERIFIED STATUS:
- Phases 1–3 completed and published.
- All eight revised Pexels sources approved by Liat.
- Original Version B song approved and preserved.
- All 16 original production scenes completed.
- A playable scene-only rough preview exists.
- Resolution: 1920x1080.
- Frame rate: 30 FPS.
- Frame count: 1273.
- Duration: 42.433 seconds.
- Maximum beat-cut deviation: 0.5 frame.
- Audio/video duration difference: 1.33 ms.

REMAINING WORK:
- Resolve FFmpeg accessibility.
- Acquire and integrate eight approved stock videos.
- Verify actual Hebrew lyric timing.
- Complete subtitles and title correction.
- Render the complete music video.
- Execute all validation checks.
- Publish eligible production materials to GitHub.

FIRST:
Verify that the copied project is complete.
Check Git status, original file hashes, existing assets
and available disk space.

Update paths that reference the old location.
Configure all heavy rendering, cache, temporary and
intermediate files to use drive D.

Resume using the existing:
scripts\complete-phase4.ps1

Preserve all completed work.
Do not regenerate approved assets unnecessarily.
Do not delete the original project on drive C.

Continue autonomously from the latest checkpoint.
Do not fabricate approvals, timings or test results.

The next major deliverable must be a playable
completed music video, not another planning document.

Preserve the permanent documentation and public
GitHub publication requirements defined in AGENTS.md.

Report actual results and remaining blockers.

## Phase 5 student creative direction and display transcript

“The students especially liked the original 16-panel Phase 3 storyboard and want its distinctive creative elements to appear in the final film.” The student required Wednesday at 15:00, growing assignments, whispered reaction, absurd hallucination objects, contrasting reactions and typing, success check, multiplying prompts, coffee cup, system warning, frozen cursor and depleted token display, dramatic countdown and golden shared final-token payoff. The authoritative transcript is preserved verbatim in [lyrics-display.txt](lyrics-display.txt). The principal requirements were retaining all eight actual licensed clips, original audio and assets, preserving baseline cut boundaries, creating final-v2.mp4 separately, rendering the entire alternate film through a single JSON change, independently auditing all requirements, publishing only eligible assets and providing local review, reflection templates and manual submission checklist. The workstation path is excluded from the public representation.

## Phase 5 full student request (verbatim with workstation path redacted)

PHASE 5 — FINAL CREATIVE POLISH AND SUBMISSION READINESS

Project: HW5 — Beat-Synced Video Editing
Group: LIATLVNT
Students: Liat and Livnat
Workspace: [redacted workstation path]
Repository: https://github.com/liatkaf/HW5-Beat-Synced-Video

Act as a senior animation director, cinematic video
editor, FFmpeg engineer and independent academic auditor.

Execute autonomously. Do not interrupt the workflow
with routine questions or approval requests.
Resolve technical problems independently and report
remaining blockers at the end.

Read AGENTS.md, the original lecturer materials,
README.md, REQUIREMENTS.md, TASKS.md, PROMPTS.md,
the Phase 3 storyboard and the Phase 4 production report.

Resume the existing project without restarting production.

1. PRESERVE EXISTING WORK

- Preserve final.mp4 as the original baseline.
- Preserve the approved Version B song.
- Preserve all original artwork, source footage,
  character references and existing production files.
- Record the baseline SHA-256 and technical metadata.
- Preserve Livnat's branch and genuine contributions.
- Use drive D for production, rendering and caches.
- Do not delete or modify the original project on C.

2. RESTORE THE ORIGINAL STORYBOARD'S CREATIVE QUALITY

IMPORTANT:

The students especially liked the original 16-panel
Phase 3 storyboard and want its distinctive creative
elements to appear in the final film.

Inspect the original storyboard contact sheet and all
individual panels under artifacts/phase3-review/.

Use the existing original visual assets wherever possible.

The final result should feel like a coherent cinematic
3D comedy short film, not an animated slideshow.

Maintain the established visual identity:

- Cinematic 3D Comedy.
- Expressive, exaggerated facial reactions.
- Warm university classroom atmosphere.
- Purple accents for Liat.
- Cream and beige accents for Livnat.
- Blue and purple technology-related lighting.
- Red lighting for error and deadline moments.
- Warm golden lighting for the final humorous payoff.

Maintain character consistency:

Liat:
- Light blonde hair.
- Blue eyes.
- Purple clothing.
- Expressive, humorous reactions.

Livnat:
- Blonde hair.
- Green eyes.
- Religious woman with partial head covering.
- Cream or beige clothing.

3. REINTEGRATE THE APPROVED STORYBOARD ELEMENTS

Restore or improve the following visual moments:

Scene 01:
Make Wednesday at 15:00 clearly visible.

Scene 02:
Animate growing stacks of assignments and papers
in synchronization with musical beats.

Scene 03:
Use an expressive cinematic close-up of Liat
whispering to Livnat.

Scene 04:
Show the AI model hallucinating absurd objects
inside the computer screen, using the original
storyboard's humorous visual language.

Scenes 05–08:
Emphasize exaggerated reactions, split-screen
composition, frantic typing and the contrast
between both characters.

Scene 09:
Present a glowing document with a success checkmark,
creating a brief illusion of success.

Scenes 10–11:
Animate floating prompts, chat windows and AI interface
elements multiplying around the characters.
Preserve the coffee cup and chaotic visual humor.

Scene 12:
Animate the red system error and warning interface.

Scene 13:
Restore exaggerated close-up reactions and frustration.

Scene 14:
Show a frozen computer cursor and a visibly
depleting token meter.

Scene 15:
Use a dramatic deadline countdown.

Scene 16:
Create a memorable ending involving the final token,
a humorous shared reaction and a golden visual payoff.

Use beat-synchronized animations where appropriate.

Do not regenerate the entire visual package if existing
approved assets can achieve the desired result.

4. IMPROVE CINEMATIC MOTION

Apply purposeful motion to existing compositions:

- Camera push-ins and pull-outs.
- Subtle parallax and depth.
- Animated interface elements.
- Moving particles and relevant lighting changes.
- Beat-synchronized scaling.
- Split-screen transitions.
- Animated document stacks.
- Floating prompt cards.
- Countdown and token-meter animation.

Avoid excessive visual effects and random motion.

Do not misrepresent animated still images as fully
animated character footage.

5. IMPROVE STOCK VIDEO INTEGRATION

The eight licensed stock videos must remain included.

Replace the repetitive large fixed picture-in-picture
composition with more varied and meaningful layouts.

Integrate stock footage through:

- Computer screens.
- Cinematic cutaways.
- Digital visualizations.
- Relevant environmental elements.
- Purposeful transitions between original scenes.

Maintain sufficient visibility and narrative relevance
for all eight distinct video sources.

Do not remove mandatory footage merely to improve
the appearance of the film.

Verify compliance with the lecturer's actual clip
requirements and disclose any uncertainty.

6. CORRECT ALL HEBREW SUBTITLES

The following is the student-approved authoritative
subtitle transcript.

[Verse]

יום רביעי בשלוש, שוב בינה מלאכותית יוצרת

עוד מטלה באורך הגלות

ליאת לוחשת: זה פשוט לא ייתכן!

המודל שוב הוזה ומתעכב, המוח מתאבן

[Chorus]

לבנת וליאת, כל אחת מול מסך משלה

נותנות נשמה, נותנות את הגרסה הכי בשלה

טובעות בפרומפטים, בלי שום נתיב

והמסך מהבהב, מסרב להגיב

[Outro]

הדדליין סוגר עלינו בלי שום רחמים

דוקטור יורם, רק תוסיף לנו טוקנים!

MANDATORY SUBTITLE REQUIREMENTS:

- Use the exact approved wording above.
- Do not translate words into English.
- Do not use PROMPTIM, TOKENIM or DEADLINE
  in the displayed Hebrew subtitles.
- Preserve correct Hebrew spelling and punctuation.
- Preserve correct RTL rendering.
- Do not display Verse, Chorus or Outro labels.
- Verify subtitle timings against the actual song
  wherever reliable audio verification is available.
- Preserve previously verified sung boundaries unless
  actual evidence supports a timing correction.
- If the actual sung words differ from the approved
  transcript, document the discrepancy.
- Do not modify or regenerate the approved song.
- Use readable typography and safe screen margins.
- Split longer sentences into readable subtitle lines
  without changing their wording.
- Avoid covering faces and important visual elements.
- Inspect every rendered Hebrew subtitle.

Preserve the original Suno lyric records and music
experiment documentation.

Treat the updated subtitle transcript as a separate
student-approved display version.

7. PRESERVE TECHNICAL QUALITY

Maintain:

- 1920 x 1080 resolution.
- 30 FPS.
- Approximately 42.433 seconds.
- Expected 1,273 decoded frames.
- Approved Version B audio.
- Existing beat-aligned cut boundaries.
- Maximum beat deviation within the original checker
  tolerance.
- Audio/video duration difference within the lecturer's
  permitted tolerance.
- All required overlays, title, transitions and subtitles.

Render the improved film as final-v2.mp4.

Do not overwrite the original final.mp4.

8. COMPLETE THE JSON REPLACEMENT EXPERIMENT

Complete the lecturer's required full-film experiment.

- Use an isolated timeline copy.
- Change only one clip source reference in JSON.
- Rebuild the entire film using the same single command.
- Do not modify rendering code for this experiment.
- Verify that all other cuts and timings remain unchanged.
- Capture authentic before-and-after evidence.
- Record actual commands, render times and AI requests.
- Report actual token consumption only if available.
- Preserve the approved production timeline separately.

9. COMPLETE RED TEAM VALIDATION

Run all existing automated tests and unchanged
lecturer validation scripts.

Review every academic requirement independently.

Classify each requirement:

PASS
PARTIAL
FAIL
REQUIRES HUMAN VERIFICATION

Check technical quality, creativity, licensing,
reproducibility and evidence completeness.

Do not fabricate verification results.

Review representative rendered frames and verify
actual browser playback.

Provide a justified recommended self-assessment grade
and identify remaining risks.

10. COMPLETE DOCUMENTATION AND GITHUB PUBLICATION

Update:

README.md
REQUIREMENTS.md
TASKS.md
PROMPTS.md
ai-usage.md
COLLABORATION.md
Production report
Creative improvement report
Subtitle correction report
JSON replacement experiment report
Final Red Team audit
Submission checklist

Document the student's exact creative feedback and
the rationale behind every major improvement.

Publish all eligible and reviewed project materials:

- Original storyboard and individual panels.
- Character designs.
- Approved production artwork.
- Creative decisions and rejected alternatives.
- Rendering scripts and commands.
- Timeline and beat analysis.
- Subtitle transcript and timing files.
- Authentic before-and-after screenshots.
- Test results and validation evidence.
- Complete AI prompt archive.
- Licensing documentation.
- Development history and lessons learned.

The lecturer must be able to understand the thought
process behind the entire project.

Exclude credentials, personal data, restricted footage,
unauthorized music files, lecturer-owned raw materials
and temporary files.

Do not publicly publish the completed music video
unless distribution rights have been verified and
publication is authorized.

Verify anonymous GitHub access, published file
integrity and remote commit hashes.

Preserve Livnat's independent branch.

11. FINAL REVIEW AND HANDOFF

Create a portable local HTML review page containing:

- Original final.mp4.
- Improved final-v2.mp4.
- Original storyboard.
- Before-and-after visual comparisons.
- Final subtitle transcript.
- Creative improvement summary.
- Actual validation results.
- GitHub link.
- Submission checklist.

Provide a simple PowerShell command to open
the review page in Google Chrome.

Prepare separate personal reflection templates
for Liat and Livnat without inventing their opinions.

Finish with:

- Final video path.
- Review page path.
- Actual test and checker results.
- GitHub publication status.
- Recommended self-assessment grade.
- Remaining limitations.
- Exact student actions before submission.

If the sandbox blocks publication, prepare one
validated PowerShell completion script.

Do not submit to Moodle.

Complete all feasible work in this execution.

## Phase 6 full student request (verbatim with workstation path redacted)

PHASE 6 — COMPLETE STORYBOARD-DRIVEN VIDEO REBUILD

Project: HW5 — Beat-Synced Video Editing
Group: LIATLVNT
Students: Liat and Livnat
Workspace: [redacted workstation path]
Repository: https://github.com/liatkaf/HW5-Beat-Synced-Video

Act as a senior animation director, cinematic editor,
visual consistency specialist and FFmpeg engineer.

CRITICAL STUDENT FEEDBACK:

The student has rejected final-v2.mp4.

The previous revisions did not remain sufficiently faithful
to the original approved Phase 3 storyboard.

This is NOT another polishing iteration.

Create a completely new visual edit of the music video
using the original approved 16-panel storyboard as
the mandatory visual blueprint.

Execute autonomously. Do not ask routine questions.
Resolve technical issues independently and report
limitations honestly at the end.

1. PRESERVE ALL EXISTING WORK

Read AGENTS.md, the original lecturer materials,
REQUIREMENTS.md, storyboard.md, character-design.md,
visual-direction.md and the existing production reports.

Preserve:

- final.mp4.
- final-v2.mp4.
- The approved Version B song.
- All existing source media and original artwork.
- Existing validation results and Git history.
- Livnat's independent branch and contributions.

Use drive D for all production and temporary files.

The new deliverable must be named:

final-v3-storyboard.mp4

Do not overwrite either previous version.

2. STORYBOARD IS THE SINGLE VISUAL SOURCE OF TRUTH

Locate the original approved storyboard contact sheet
and all 16 individual storyboard panels in:

artifacts/phase3-review/

Inspect the actual original images before production.

Use the individual approved storyboard images directly
as the visual foundation of the new film.

Do not replace them with unrelated interpretations.

Do not use Phase 4 or Phase 5 scene compositions
as the starting point for this new edit.

For every shot, preserve:

- Original framing and composition.
- Character poses and facial expressions.
- Character appearance and clothing.
- Lighting and color palette.
- Original classroom environment.
- Original visual objects.
- Narrative purpose.

Use clean, high-resolution individual assets.

If only a contact-sheet crop is available, locate the
original source or faithfully restore the individual
panel at production resolution.

Remove storyboard numbering and contact-sheet borders.

The student should immediately recognize every scene
from the approved storyboard when watching the film.

3. EXACT SCENE-BY-SCENE REQUIREMENTS

SCENE 01
Liat and Livnat in the university classroom.
Preserve the original composition with the wall clock.
Clearly establish Wednesday at 15:00.

SCENE 02
Growing stacks of assignments and paperwork.
Animate the increasing paper piles and arrows.
Keep the original warm classroom atmosphere.

SCENE 03
Liat whispers to Livnat.
Preserve the original intimate framing, dramatic
expressions and whispering pose.

SCENE 04
The computer displays hallucinated objects:
a yellow duck, rocket, pineapple and grand piano.

These exact humorous objects are essential.
Do not substitute generic technology graphics,
glowing cubes or unrelated stock footage.

SCENE 05
Both characters react with exaggerated surprise
while looking at the computer.

SCENE 06
Preserve the original diagonal split-screen.
Liat is frustrated while Livnat continues typing.

SCENE 07
Both characters work behind separate laptop screens
with purple document icons and loading indicators.

SCENE 08
Both students work intensely in the classroom.
Preserve the original composition.

SCENE 09
A glowing document with a golden success checkmark.
Animate the glow and success indicator.

SCENE 10
Multiple colorful prompt and interface cards appear
around the laptop.

SCENE 11
A steaming coffee cup surrounded by colorful
floating prompt cards.
Preserve the original arrangement and visual language.

SCENE 12
A red system warning displayed on the laptop.
Animate the warning and loading indicator.

SCENE 13
Exaggerated dramatic reactions in a split-screen.
Preserve the character close-ups.

SCENE 14
Frozen cursor, ice effect and depleting token meter.
Preserve the original dark technology interface.

SCENE 15
Dramatic red countdown above both students.
Preserve their original determined expressions.

SCENE 16
Both characters smile with renewed hope.
Preserve the golden token and original warm ending.
Animate the final token as the humorous payoff.

All 16 original storyboard concepts are mandatory.

4. ANIMATION AND VISUAL QUALITY

Animate the original storyboard artwork rather than
placing generic graphic elements on top of it.

Use available authorized animation capabilities.

Where technically possible, animate:

- Growing paper stacks.
- Floating objects in the AI hallucination scene.
- Loading progress bars.
- Floating prompt cards.
- Coffee steam.
- Warning lights.
- Frozen cursor effects.
- Countdown digits.
- Token depletion.
- Golden final token.
- Cinematic camera movement and subtle depth.

Match the depth, colors, lighting and apparent
three-dimensional style of the original artwork.

Do not introduce:

- Large rectangular stock-video windows.
- Unrelated abstract technology footage.
- Generic glowing cubes.
- Flat labels that visually disconnect from the scene.
- Unnecessary English interface captions.
- New character designs.
- Different illustration styles.

If full character animation is not available,
use faithful cinematic motion of the original artwork.

Do not claim that animated still images constitute
full character animation.

Do not sacrifice storyboard fidelity merely to add motion.

5. LICENSED FOOTAGE REQUIREMENT

The lecturer's requirement for eight licensed video
clips must still be addressed.

Review the exact lecturer wording.

Use the storyboard compositions as the visual priority.

Where suitable, integrate licensed video material
naturally into existing computer screens, interface
elements, backgrounds or other appropriate areas.

The footage must remain genuinely visible, meaningful,
properly credited and compliant with the assignment.

Do not replace an original storyboard scene with
an unrelated full-screen stock video.

Do not use tiny or invisible footage merely to
artificially satisfy the required clip count.

If the original eight sources do not fit the storyboard,
select more suitable licensed sources where possible.

If strict storyboard fidelity and the lecturer's
footage requirement genuinely conflict, document the
specific conflict and preserve the approved visual
master rather than silently compromising its design.

Do not falsely claim lecturer compliance.

6. APPROVED SONG AND SUBTITLES

Use the existing approved Version B song unchanged.

Use the following exact student-approved Hebrew
subtitle transcript:

יום רביעי בשלוש, שוב בינה מלאכותית יוצרת
עוד מטלה באורך הגלות
ליאת לוחשת: זה פשוט לא ייתכן!
המודל שוב הוזה ומתעכב, המוח מתאבן
לבנת וליאת, כל אחת מול מסך משלה
נותנות נשמה, נותנות את הגרסה הכי בשלה
טובעות בפרומפטים, בלי שום נתיב
והמסך מהבהב, מסרב להגיב
הדדליין סוגר עלינו בלי שום רחמים
דוקטור יורם, רק תוסיף לנו טוקנים!

Preserve verified sung timing unless actual evidence
supports a correction.

Maintain correct Hebrew RTL rendering, punctuation,
readability and safe screen margins.

Avoid covering important storyboard elements.

Do not generate or modify the approved song.

7. TECHNICAL IMPLEMENTATION

Create a separate storyboard-driven timeline and
reusable rendering configuration.

Preserve the original approved scene-to-beat
alignment wherever possible.

Maintain:

- 1920 x 1080 resolution.
- Constant 30 FPS.
- Approximately 42.433 seconds.
- Expected 1,273 decoded frames.
- Approved audio track.
- Beat-aligned cuts.
- Required title, transition and overlays.
- Faster chorus editing.
- Lecturer synchronization tolerances.

Keep the entire production reproducible through JSON
and a single rendering command.

Run all existing tests and the unchanged
original lecturer checker.

Repeat the JSON-only clip replacement experiment
against the new production timeline.

8. MANDATORY STORYBOARD FIDELITY AUDIT

Compare all 16 finished scenes individually against
the corresponding original storyboard panels.

Create a visual comparison gallery with:

- Original approved storyboard panel.
- Actual rendered frame from the corresponding scene.
- Scene description.
- Implemented animation.
- Any remaining differences.

Inspect actual decoded frames.

Do not mark a scene as complete merely because
its narrative description matches.

Check composition, characters, objects, lighting,
visual style and framing.

Correct material deviations before final rendering.

9. DOCUMENTATION AND PUBLICATION

Record that the student rejected the previous visual
approach and requested a storyboard-driven rebuild.

Preserve the previous production history.

Update README.md, TASKS.md, PROMPTS.md,
REQUIREMENTS.md and the production reports.

Publish all eligible and reviewed new materials:

- Storyboard-driven timeline and rendering scripts.
- Original-to-rendered visual comparison gallery.
- Creative decision records.
- Genuine production screenshots.
- Testing and validation results.
- Licensing records.
- New replacement experiment evidence.

Keep restricted raw media, music recordings,
credentials and private material out of GitHub.

Do not publish the complete film publicly unless
distribution rights have been verified and authorized.

Verify public repository accessibility and
publication integrity.

10. FINAL DELIVERY

Deliver:

- final-v3-storyboard.mp4.
- New storyboard-driven timeline.
- Complete 16-scene visual comparison.
- Actual validation results.
- Licensing and lecturer-compliance assessment.
- Updated GitHub documentation.
- Local HTML review page with the new film and
  side-by-side storyboard comparisons.

Provide simple PowerShell commands to open the
new film and review page in Chrome.

Report all remaining limitations honestly.

Do not submit to Moodle.

SUCCESS CRITERION:

The new video must visibly resemble the original,
approved 16-panel storyboard brought to life.

Storyboard fidelity is the central creative goal.
Technical compliance must be preserved and
independently verified.

## Phase 7A and 7B
Student rejected the low-resolution master, approved the cinematic pilot methods and requested all sixteen scenes, eight meaningful footage uses, exact subtitles, full validation and repository evidence. [Exact pilot image prompts](artifacts/phase7b-scenes/pilot-prompts.md) · [Exact Phase 7B image prompts](artifacts/phase7b-scenes/imagegen-prompts.json).

Exact student instructions: [Phase 7A](docs/phase7a-student-request.md) and [Phase 7B](docs/phase7b-student-request.md), with workstation path redacted. Exact local versions are retained.

Final handoff instruction approved the definitive cinematic louder film and requested non-creative technical verification, final documentation, publication of eligible process evidence, and controlled lecturer access. [Final handoff report](docs/final-production-report.md).

[Exact final handoff student instruction](docs/final-student-request.md) (workstation path redacted; verbatim local copy preserved).

Recovered original Version A Suno style input and six historical Claude requests from Livnat’s independent branch. [Exact prompt and authorship evidence](docs/livnat-contribution-evidence.md). Actual B input and exact token totals remain unavailable.

[Exact academic evidence instruction](docs/academic-excellence-student-request.md) (workstation path redacted; local verbatim copy preserved).
