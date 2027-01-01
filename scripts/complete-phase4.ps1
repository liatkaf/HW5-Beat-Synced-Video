# One normal-Windows-PowerShell production command. No installs, publishing, or Moodle.
[CmdletBinding()]
param([switch]$NoOpen)
$ErrorActionPreference='Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
. (Join-Path $PSScriptRoot 'configure-phase4-storage.ps1')
Configure-LiatlvntStorage
. (Join-Path $PSScriptRoot 'resolve-ffmpeg.ps1')
Resolve-LiatlvntFfmpeg
& (Join-Path $PSScriptRoot 'verify-phase4-environment.ps1')
if($LASTEXITCODE -ne 0){throw 'Installed-environment verification failed.'}
Invoke-LiatlvntPython scripts/acquire_phase4_sources.py
if($LASTEXITCODE -ne 0){throw 'Approved source acquisition/verification incomplete. Preserve actual acquired clips and rerun.'}
$reviewCandidates=@()
foreach($folder in @((Get-Location).Path,(Join-Path (Get-Location).Path 'work'),(Join-Path ([System.IO.Path]::GetPathRoot((Get-Location).Path)) 'Downloads'),(Join-Path $env:USERPROFILE 'Downloads'))){
    $reviewCandidates += @(Get-ChildItem -LiteralPath $folder -File -Filter 'lyric-timing-reviewed*.json' -ErrorAction SilentlyContinue)
}
$review=$reviewCandidates | Sort-Object LastWriteTime -Descending | Select-Object -First 1
# Produce and validate the actual-media rough first, preserving any existing verified rough.
if(-not(Test-Path -LiteralPath rough.mp4 -PathType Leaf)){
    Invoke-LiatlvntPython scripts/prepare_phase4_timeline.py
    if($LASTEXITCODE -ne 0){throw 'Actual-media rough timeline preparation failed.'}
    Invoke-LiatlvntPython scripts/render_video.py --rough-only
    if($LASTEXITCODE -ne 0){throw 'Actual-media rough render failed.'}
}else{
    if(-not(Test-Path -LiteralPath timeline-rough.json -PathType Leaf)){throw 'Existing rough timeline missing.'}
    # Existing rough is not overwritten. Probe it and check exact rough timeline frame count.
    $existing = & ffprobe -v error -show_streams -of json rough.mp4
    if($LASTEXITCODE -ne 0){throw 'Existing rough is unreadable.'}
    $streams=($existing -join "`n"|ConvertFrom-Json).streams
    $video=@($streams|Where-Object codec_type -eq video)
    $audio=@($streams|Where-Object codec_type -eq audio)
    if($video.Count -ne 1 -or $audio.Count -ne 1 -or [int]$video[0].nb_frames -ne 1273 -or $video[0].width -ne 1920 -or $video[0].height -ne 1080 -or $video[0].r_frame_rate -ne '30/1'){throw 'Existing rough differs from production requirements; preserve it and inspect.'}
}
$film='rough.mp4'
$timelinePath='timeline-rough.json'
if($review){
    Invoke-LiatlvntPython scripts/prepare_phase4_timeline.py --review $review.FullName
    if($LASTEXITCODE -ne 0){throw 'Human lyric review failed validation. Existing playable rough preserved; no final fabricated.'}
    if(-not(Test-Path -LiteralPath final.mp4 -PathType Leaf)){
        Invoke-LiatlvntPython scripts/render_video.py
        if($LASTEXITCODE -ne 0){throw 'Final render failed. Existing playable rough preserved.'}
    }
    $film='final.mp4';$timelinePath='timeline.json'
}
$evidence=Join-Path 'work' ('phase4-first-cut-evidence-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
New-Item -ItemType Directory -Path $evidence | Out-Null
$timeline=Get-Content -Raw -Encoding UTF8 -LiteralPath $timelinePath|ConvertFrom-Json
& ffprobe -v error -show_format -show_streams -of json $film | Set-Content -Encoding UTF8 (Join-Path $evidence 'ffprobe.json')
if($LASTEXITCODE -ne 0){throw 'FFprobe failed.'}
$frames=@(
    @{Name='title-before';Frame=[Math]::Max(0,$timeline.title.entrance_start_frame-3)},
    @{Name='title-entrance';Frame=$timeline.title.entrance_start_frame+5},
    @{Name='title-hold';Frame=$timeline.title.hold_start_frame+2},
    @{Name='title-exit';Frame=$timeline.title.exit_start_frame+5},
    @{Name='transition';Frame=$timeline.transition.center_frame},
    @{Name='ending';Frame=$timeline.frame_count-20}
)
foreach($slot in $timeline.slots){
    $frames+=@{Name=$slot.scene_id;Frame=[int][Math]::Floor(($slot.start_frame+$slot.end_frame)/2)}
}
foreach($entry in $frames){
    $seconds=($entry.Frame/30.0).ToString('0.000000',[Globalization.CultureInfo]::InvariantCulture)
    $picture=Join-Path $evidence ($entry.Name+'.png')
    & ffmpeg -nostdin -v error -n -ss $seconds -i $film -frames:v 1 $picture
    if($LASTEXITCODE -ne 0 -or -not(Test-Path $picture)){throw "Actual frame capture failed: $picture"}
}
# Genuine 4x4 contact sheet from decoded scene captures.
Add-Type -AssemblyName System.Drawing
$sheet=New-Object Drawing.Bitmap(1920,1080)
$graphics=[Drawing.Graphics]::FromImage($sheet)
try {
    for($i=0;$i -lt 16;$i++){
        $scene=$timeline.slots[$i].scene_id
        $im=[Drawing.Image]::FromFile((Join-Path $evidence ($scene+'.png')))
        try{$graphics.DrawImage($im,($i%4)*480,[int][Math]::Floor($i/4)*270,480,270)}finally{$im.Dispose()}
    }
    $sheet.Save((Join-Path $evidence 'contact-sheet.png'),[Drawing.Imaging.ImageFormat]::Png)
}finally{$graphics.Dispose();$sheet.Dispose()}
# Actual timeline visualization, based on the exact timeline used.
$bitmap=New-Object Drawing.Bitmap(1600,470)
$g=[Drawing.Graphics]::FromImage($bitmap);$font=New-Object Drawing.Font('Segoe UI',17);$small=New-Object Drawing.Font('Segoe UI',10)
$navy=[Drawing.ColorTranslator]::FromHtml('#20283E')
$cream=[Drawing.ColorTranslator]::FromHtml('#E5DAC9')
$amber=[Drawing.ColorTranslator]::FromHtml('#E4AE62')
$purple=[Drawing.ColorTranslator]::FromHtml('#8274B8')
$red=[Drawing.ColorTranslator]::FromHtml('#DD6268')
$brush=New-Object Drawing.SolidBrush($navy)
try{
    $g.Clear($cream)
    $g.DrawString("JUST ONE MORE PROMPT — actual $film timeline",$font,$brush,40,25)
    $g.DrawString("Frame count: $($timeline.frame_count) at 30 FPS · $($timeline.timing_status)",$small,$brush,40,75)
    $beats=(Get-Content -Raw -Encoding UTF8 beats.json|ConvertFrom-Json).beats
    $pen=New-Object Drawing.Pen($navy,1)
    try{foreach($beat in $beats){$x=50+1500*($beat*30/$timeline.frame_count);$g.DrawLine($pen,[float]$x,130,[float]$x,180)}}finally{$pen.Dispose()}
    foreach($slot in $timeline.slots){
        $x=50+1500*($slot.start_frame/$timeline.frame_count);$width=1500*(($slot.end_frame-$slot.start_frame)/$timeline.frame_count)
        $color=if($slot.section_proposed -eq 'Chorus'){$purple}elseif($slot.section_proposed -eq 'Outro'){$red}else{$amber}
        $fill=New-Object Drawing.SolidBrush($color)
        try{$g.FillRectangle($fill,[float]$x,205,[float]$width,110)}finally{$fill.Dispose()}
        $g.DrawString($slot.scene_id,$small,$brush,[float]$x,220)
        if($slot.stock_layers.Count -gt 0){$g.DrawString('stock',$small,$brush,[float]$x,265)}
    }
    $g.DrawString('Sixteen absolute frame slots; eight actual credited stock display layers; no source audio.',$small,$brush,50,350)
    $bitmap.Save((Join-Path $evidence 'timeline.png'),[Drawing.Imaging.ImageFormat]::Png)
}finally{$brush.Dispose();$small.Dispose();$font.Dispose();$g.Dispose();$bitmap.Dispose()}
$savedPreference = $ErrorActionPreference
try {
    # unittest reports its normal progress to stderr; Windows PowerShell 5.1 must
    # not interpret that progress as a terminating native error.
    $ErrorActionPreference = 'Continue'
    Invoke-LiatlvntPython python -B -m unittest discover -s tests -v 2>&1 |
        ForEach-Object { if ($_ -is [System.Management.Automation.ErrorRecord]) { $_.Exception.Message } else { $_ } } |
        Out-File -Encoding UTF8 (Join-Path $evidence 'tests.txt')
    $testExit = $LASTEXITCODE
} finally { $ErrorActionPreference = $savedPreference }
if($testExit -ne 0){Write-Warning 'One or more automated tests failed; inspect actual evidence.'}
Invoke-LiatlvntPython check_project.py | Tee-Object -FilePath (Join-Path $evidence 'check-project.txt')
$checkerExit=$LASTEXITCODE
Write-Host "Original lecturer checker exit: $checkerExit. Actual evidence: $evidence"
if(-not $review){Write-Host 'Rough cut rendered. Actual sung timing review remains required before final.'}
if(-not $NoOpen){
    Start-Process -FilePath (Join-Path (Get-Location).Path $film)
    if(-not $review){Start-Process -FilePath (Join-Path (Get-Location).Path 'work/phase4-listening-assisted.html')}
}
