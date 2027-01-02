# Full-film JSON-only replacement experiment

Two complete renders used the same renderer and original audio. Production used timeline-cinematic.json; the isolated [alternative JSON](../artifacts/phase7b-validation/timeline-alternative.json) differs exclusively at slots[14].stock_use.clip, replacing stock-08.mp4 with stock-01.mp4 at the same position and duration. No rendering code was changed between commands.

\`\`\`powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\render-cinematic.ps1 -Timeline timeline-cinematic.json -Output final-v4-cinematic.mp4
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\render-cinematic.ps1 -Timeline artifacts/phase7b-validation/timeline-alternative.json -Output work/phase7b-cinematic/alternative-full.mp4
\`\`\`

The actual render entry used the same underlying Python command with --timeline and --output, configured project tools and drive-D cache. Production elapsed 626.194 seconds; alternate 645.619 seconds. Both decoded fully at 1920 × 1080, 30 CFR, 1,273 frames and 42.433333 seconds. All other JSON fields and all 15 untouched normalized slot SHA-256 values were exactly identical; the replaced slot 15 hash differs. Actual before/after decoded frames are in the local review. The screenshots show the raw stock cutaways and are retained privately under publication policy. No additional image or music generation was requested for this experiment; exact assistant token consumption unavailable.

[Complete measured results](../artifacts/phase7b-validation/verification.json) · [All slot SHA-256 values](../artifacts/phase7b-validation/replacement-slot-hashes.json).
