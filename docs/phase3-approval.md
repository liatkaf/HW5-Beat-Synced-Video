# Consolidated Phase 3 approval gate

## Status

Version B is already approved (42.421 s, 119.0876 BPM, 80 supported beats). This package proposes the complete 16-shot creative sequence. No external asset download, acquisition, production video generation, final storyboard timing, final timeline or render has occurred.

- [Creative brief](../brief.md)
- [Character design and reference sheet](../character-design.md)
- [Visual direction and storyboard contact sheet](../visual-direction.md)
- [Detailed story and shot table](../storyboard.md)
- [Machine-readable shot list](../shotlist.json)
- [Media candidates and rights](../media-candidates.md)
- [Timeline proposal](../timeline-proposal.json) and [visualization](../artifacts/phase3-review/timeline-proposal.png)

## Actual timing and limits

Proposed cut positions are rounded independently from the absolute supported beat timestamps to 30 fps frames. 1273 frames (42.433333 s) differ from the decoded song by 12.3333 ms. All 15 interior cuts are at most 16.6667 ms / 0.5 frames from their supported beats, zero gaps/overlaps, no unsupported position used. Original lecturer tolerance is 1.5 frames (50 ms); internal limit 1 frame. Five original `check_sync` checks passed on a local isolated copy of the original checker and proposal; the full checker is not a completed-film claim. Provisional mean slot durations are Verse 3.3667 s, Chorus 1.9000 s, Outro 4.25 s. Faster proposed pace requires confirmation of where the chorus is actually sung.

The actual approved lyric text has Verse 4, Chorus 4 and Outro 2 lines. No local Whisper, faster-whisper, Vosk, SpeechRecognition or model cache was available in the current sandbox. Written section structure is verified; the actual lyric/section start and end times in the recording remain unverified. The proposal maps the lyric order to musical cuts, with provisional verse-to-chorus boundary near 16.840 s and chorus-to-outro near 33.936 s. These are editorial hypotheses, not audio transcription or sung timestamps. Do not use these values as SRT or final section markers until verified.

The four earlier unsupported estimates are 0.160309, 2.174840, 6.203902 and 41.961823 seconds. A separate 50 ms pre/post RMS inspection is saved in the local `gap-review.json`; changes in energy alone are insufficient to establish musical beat identity. All four are excluded from cuts, so no extra beat approval is needed for this numerical proposal. Existing beat data and approved audio remain unchanged.

## Required human decisions

1. Approve the proposed Liat and Livnat character designs, outfits, facial consistency and unified art direction. The mandatory traits are already specified.
2. Approve the narrative/storyboard sequence and shot list (conditional on lyric timing corrections), the eight named stock candidates for controlled screen-integration use, and the planned original 3D motion assets. If the teacher has clarified AI-assisted/student-created animation or composite-insert counting, record the clarification. No download or production scene creation until approval.
3. Confirm local listening results for the actual song and the click track, and mark real sung line boundaries / section boundaries before final timeline cuts. A listening review can be performed by Liat and/or Livnat; no claim has been made that it already occurred.

### Listening procedure (single pass plus spot-check)

Open `song.mp3` and `work/production-click.wav` locally using the default player (PowerShell `Start-Process -FilePath .\song.mp3` and `Start-Process -FilePath .\work\production-click.wav`). Listen against `lyrics.txt`. Mark the first audible syllable and final syllable of each of the ten lines (L1–L10) as seconds from playback, plus any repeats or omissions. Mark the actual start of chorus and outro, and note ambiguous words. Recheck each boundary at 0.5x if the player supports it, then listen to the click track at the start, middle and end. If a click feels early/late or absent, record its approximate time; do not silently add a grid beat. Review the four flagged estimates only if needed for edits. Record reviewer/date and actual observations. A timestamp independently observed from playback or verified local transcription may replace a proposed association; review the storyboard after corrections, then create `timeline.json` and SRT with the confirmed timing.

| Lyric line | Written section | Actual start | Actual end | Observation |
|---|---|---|---|---|
| 1 | Verse | pending | pending | |
| 2 | Verse | pending | pending | |
| 3 | Verse | pending | pending | |
| 4 | Verse | pending | pending | |
| 5 | Chorus | pending | pending | |
| 6 | Chorus | pending | pending | |
| 7 | Chorus | pending | pending | |
| 8 | Chorus | pending | pending | |
| 9 | Outro | pending | pending | |
| 10 | Outro | pending | pending | |

After approval (Phase 3 continuation), acquire only approved/authorized footage, document actual creator, URL/provenance, usage permission, duration and approver; verify a minimum of eight qualifying distinct actual clips, normalize video and mute original clip audio. Then reconcile actual sung timings and finalize `timeline.json`, `timeline.png` and validation. No final render until Phase 4 is authorized.

## Subsequent student approval

Liat approved both existing character designs, visual identity, palette, creative concept and 16-shot storyboard, with the continuity corrections in the Phase 4 instruction. Acquisition approval is a separate checkpoint. See [revised source approval](phase4-source-approval.md), [production checkpoint](phase4-production-checkpoint.md). Actual sung timing pending.
