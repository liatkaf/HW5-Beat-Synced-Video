# Normal Windows PowerShell 5.1 entry point for the approved Phase 4 cut.
# No network, downloads, installations, publication, or replacement of existing output.
[CmdletBinding()]
param([switch]$ValidateOnly)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
. (Join-Path $PSScriptRoot 'configure-phase4-storage.ps1')
Configure-LiatlvntStorage
. (Join-Path $PSScriptRoot 'resolve-ffmpeg.ps1')
Resolve-LiatlvntFfmpeg
foreach ($name in @('ffmpeg','ffprobe')) {
    if (-not (Get-Command $name -ErrorAction SilentlyContinue)) {
        throw "$name is unavailable in this terminal. Use the READY Windows PowerShell environment."
    }
}
foreach ($name in @('timeline.json','lyrics.srt','sources.csv','song.mp3')) {
    if (-not (Test-Path -LiteralPath $name -PathType Leaf)) {
        throw "Approved production input missing: $name"
    }
}
if ($ValidateOnly) {
    Invoke-LiatlvntPython scripts/render_video.py --validate-only
    if ($LASTEXITCODE -ne 0) { throw 'Production preflight failed.' }
    return
}
Invoke-LiatlvntPython scripts/render_video.py
if ($LASTEXITCODE -ne 0) { throw 'Render failed; retain existing work and inspect diagnostics.' }
# Genuine evidence is extracted from the newly verified actual output.
$timeline = Get-Content -LiteralPath timeline.json -Encoding UTF8 -Raw | ConvertFrom-Json
$evidence = Join-Path 'work' ('phase4-actual-evidence-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
New-Item -ItemType Directory -Path $evidence | Out-Null
$frames = @(
    @{Name='title-entrance'; Frame=[int]$timeline.title.entrance_start_frame + 5},
    @{Name='title-hold'; Frame=[int]$timeline.title.hold_start_frame + 2},
    @{Name='title-exit'; Frame=[int]$timeline.title.exit_start_frame + 5},
    @{Name='transition'; Frame=[int]$timeline.transition.center_frame},
    @{Name='closing'; Frame=[int]$timeline.frame_count - 30}
)
foreach ($slot in $timeline.slots) {
    $frames += @{Name=('scene-' + $slot.id); Frame=[int][Math]::Floor(($slot.start_frame + $slot.end_frame) / 2)}
}
foreach ($item in $frames) {
    $seconds = ($item.Frame / 30.0).ToString('0.000000',[Globalization.CultureInfo]::InvariantCulture)
    $image = Join-Path $evidence ($item.Name + '.png')
    & ffmpeg -hide_banner -loglevel error -n -ss $seconds -i final.mp4 -frames:v 1 $image
    if ($LASTEXITCODE -ne 0 -or -not (Test-Path -LiteralPath $image)) { throw "Evidence capture failed: $image" }
}
& ffprobe -v error -show_format -show_streams -of json final.mp4 | Set-Content -Encoding UTF8 (Join-Path $evidence 'ffprobe.json')
if ($LASTEXITCODE -ne 0) { throw 'FFprobe failed.' }
Invoke-LiatlvntPython check_project.py | Tee-Object -FilePath (Join-Path $evidence 'check-project.txt')
if ($LASTEXITCODE -ne 0) { throw 'Lecturer checker found unfinished requirements. Review genuine results.' }
Write-Host "Verified production evidence: $evidence"
