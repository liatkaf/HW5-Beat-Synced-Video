# Full-film JSON-only replacement experiment

The production timeline is [timeline-v2.json](../timeline-v2.json). The isolated alternative changes only `slots[2].clip` from `work/phase4-scenes/S03.png` to the already acquired `clips/stock-03.mp4`. All other fields and cut boundaries stay equal. Production and alternative were each rendered in a single invocation of the same Python renderer after resolving existing D-drive tools:

```powershell
Invoke-LiatlvntPython scripts/render_phase5.py --timeline timeline-v2.json --output final-v2.mp4
Invoke-LiatlvntPython scripts/render_phase5.py --timeline work/timeline-v2-alternative.json --output work/final-v2-alternative.mp4
```

The actual renderer durations were 268.661 s (production) and 270.078 s (alternative). The experiment used one student Phase 5 instruction and deterministic rendering; exact agent tokens are unavailable. No music or character generation requests were made. Actual before-and-after decoded frames are retained locally, with the alternative raw-stock frame excluded from the public gallery. The production timeline and movie remain separate from the alternate output.

Both actual complete files decoded at 1,273 frames. [Measured outputs and timing evidence](../artifacts/phase5-validation/verification.json) and [isolated alternate timeline](../artifacts/phase5-validation/timeline-alternative.json) record the full-film result.

A further byte-by-byte hash comparison of the 16 normalized shot files showed that all 15 untouched shots are byte-identical; only slot 3 differs. [Actual per-slot hashes](../artifacts/phase5-validation/replacement-slot-hashes.json).
