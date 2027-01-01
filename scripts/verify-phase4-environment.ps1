# Verify the already-installed binaries, original lecturer checker, and original-scene filter smoke test.
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
. (Join-Path $PSScriptRoot 'configure-phase4-storage.ps1')
Configure-LiatlvntStorage
. (Join-Path $PSScriptRoot 'resolve-ffmpeg.ps1')
Resolve-LiatlvntFfmpeg
$evidence = Join-Path 'work' ('phase4-ffmpeg-check-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
New-Item -ItemType Directory -Path $evidence | Out-Null
@(& ffmpeg -version | Select-Object -First 1; & ffprobe -version | Select-Object -First 1) |
    Set-Content -Encoding UTF8 (Join-Path $evidence 'versions.txt')
Invoke-LiatlvntPython check_env.py | Tee-Object -FilePath (Join-Path $evidence 'check-env.txt')
if ($LASTEXITCODE -ne 0) { throw 'Original environment checker failed.' }
$scene='work/phase4-scenes/S03.png'
if (-not (Test-Path -LiteralPath $scene -PathType Leaf)) { throw 'Existing original scene frame missing.' }
$output=Join-Path $evidence 'scene-smoke.mp4'
& ffmpeg -nostdin -v error -n -i $scene -vf "scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,zoompan=z='1+0.07*on/29':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=30:s=1920x1080:fps=30,setsar=1,format=yuv420p,trim=end_frame=30,setpts=PTS-STARTPTS" -an -frames:v 30 -c:v libx264 -crf 18 -pix_fmt yuv420p $output
if ($LASTEXITCODE -ne 0) { throw 'Actual scene camera-motion smoke test failed.' }
$probe = & ffprobe -v error -show_streams -show_format -of json $output
if ($LASTEXITCODE -ne 0) { throw 'Smoke test FFprobe failed.' }
$probe | Set-Content -Encoding UTF8 (Join-Path $evidence 'smoke-ffprobe.json')
$video = (($probe -join "`n") | ConvertFrom-Json).streams
if ($video.Count -ne 1 -or $video[0].codec_type -ne 'video' -or $video[0].width -ne 1920 -or $video[0].height -ne 1080 -or $video[0].r_frame_rate -ne '30/1' -or [int]$video[0].nb_frames -ne 30) { throw 'Smoke test geometry/track/frame mismatch.' }
Write-Host "Actual 30-frame silent camera-motion smoke test passed. Evidence: $evidence"
