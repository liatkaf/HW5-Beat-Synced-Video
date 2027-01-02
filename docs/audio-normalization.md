# Final audio loudness normalization

The student approved the final cinematic movie and a separately normalized version, **final-v4-cinematic-louder.mp4**. No changes were made to the approved file.

| Metric | Original cinematic | Approved louder |
|---|---:|---:|
| Integrated LUFS | −16.78 | −13.00 |
| True peak dBTP | −3.28 | −1.26 |
| Loudness range LU | 5.70 | 3.70 |
| Audio duration | 42.400000 s | 42.400000 s |

The increase is 3.78 LU. The H.264 stream hash and packet timestamps are identical; all AAC PTS/DTS pairs and decoded effective audio lengths match. The final packet duration field differs but both files decode exactly 2,035,200 mono analysis samples at 48 kHz. Ten sampled waveform windows show zero lag. No video frames were re-encoded.

## Reproducibility

The exact original separately executed FFmpeg command was not supplied. Audio-only tests on the original master reproduced the approved measured level and peak within 0.02 LU/dB. The [normalization script](../scripts/normalize-final-audio.ps1) uses measured two-pass loudnorm with integrated target −13 LUFS, internal true-peak target −1.66 dBTP, LRA 11, AAC 256 kbps at 48 kHz, and video stream copy. AAC encoding can increase peak relative to the filter target.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\normalize-final-audio.ps1 -InputFile final-v4-cinematic.mp4 -OutputFile reproduced-cinematic-louder.mp4
```

The separately approved film remains authoritative. Tested audio-only reproduction is −12.98 LUFS and −1.26 dBTP, with a different AAC packet hash from the approved audio. It matches the measured level and peak to within 0.02; it is not represented as byte-identical audio. No full video rerender was performed. The script refuses to overwrite output.

[Actual measurement and alignment](../artifacts/final-validation/verification.json) · [Normalization trial evidence](../artifacts/final-validation/normalization-reproduction.json).
