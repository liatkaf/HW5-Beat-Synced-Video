# Build a public-safe aggregate comparison from the local candidate diagnostics.
[CmdletBinding()]
param(
    [string]$VersionA = 'work/phase2b/A/review-final/beat-analysis.json',
    [string]$VersionB = 'work/phase2b/B/review-final/beat-analysis.json',
    [string]$Output = 'artifacts/music-experiment-comparison.png',
    [ValidateSet('Pending','A','B')][string]$ApprovedVersion = 'Pending'
)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
Add-Type -AssemblyName System.Drawing
$a = Get-Content -Raw -Encoding UTF8 -LiteralPath $VersionA | ConvertFrom-Json
$b = Get-Content -Raw -Encoding UTF8 -LiteralPath $VersionB | ConvertFrom-Json
$bitmap = New-Object Drawing.Bitmap(1440,900)
$g = [Drawing.Graphics]::FromImage($bitmap)
$g.SmoothingMode = [Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.TextRenderingHint = [Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$ink = [Drawing.Color]::FromArgb(29,43,65)
$muted = [Drawing.Color]::FromArgb(83,102,124)
$accentA = [Drawing.Color]::FromArgb(54,87,146)
$accentB = [Drawing.Color]::FromArgb(13,139,126)
$track = [Drawing.Color]::FromArgb(231,236,243)
$white = [Drawing.Color]::White
function Text([string]$Value, [float]$X, [float]$Y, [float]$Size, [Drawing.Color]$Color, [bool]$Bold = $false) {
    $style = if ($Bold) { [Drawing.FontStyle]::Bold } else { [Drawing.FontStyle]::Regular }
    $font = New-Object Drawing.Font('Segoe UI',$Size,$style,[Drawing.GraphicsUnit]::Pixel)
    $brush = New-Object Drawing.SolidBrush($Color)
    try { $g.DrawString($Value,$font,$brush,$X,$Y) } finally { $brush.Dispose(); $font.Dispose() }
}
function Rectangle([float]$X,[float]$Y,[float]$Width,[float]$Height,[Drawing.Color]$Color) {
    $brush = New-Object Drawing.SolidBrush($Color)
    try { $g.FillRectangle($brush,$X,$Y,$Width,$Height) } finally { $brush.Dispose() }
}
function Panel([int]$X,[int]$Y,[string]$Title,[string]$Note) {
    Rectangle $X $Y 650 285 $white
    Text $Title ($X+24) ($Y+16) 26 $ink $true
    Text $Note ($X+24) ($Y+50) 17 $muted
}
function Bar([int]$X,[int]$Y,[double]$Value,[double]$Maximum,[string]$Label,[string]$Display,[Drawing.Color]$Color) {
    Text $Label $X $Y 20 $ink $true
    Text $Display ($X+305) $Y 20 $Color $true
    Rectangle $X ($Y+32) 570 20 $track
    Rectangle $X ($Y+32) ([Math]::Min(1.0,[Math]::Max(0.0,$Value/$Maximum))*570) 20 $Color
}
try {
    $g.Clear([Drawing.Color]::FromArgb(243,247,251))
    Text 'JUST ONE MORE PROMPT' 44 28 40 $ink $true
    Text 'Controlled music experiment | Production candidate measurements' 44 82 24 $muted
    Rectangle 44 124 20 20 $accentA
    Text 'A  Livnat / 108 BPM requested' 74 119 21 $ink
    Rectangle 490 124 20 20 $accentB
    Text 'B  Liat / 120 BPM requested' 520 119 21 $ink
    Panel 44 175 'Measured tempo' 'Scale: 0 to 140 BPM; requested tempo in the legend'
    Bar 68 260 $a.bpm 140 'Version A' ('{0:F2} BPM' -f $a.bpm) $accentA
    Bar 68 348 $b.bpm 140 'Version B' ('{0:F2} BPM' -f $b.bpm) $accentB
    Panel 746 175 'Decoded duration' 'Scale: 0 to 60 s; both satisfy the 30 to 60 s requirement'
    Bar 770 260 $a.duration_seconds 60 'Version A' ('{0:F3} s' -f $a.duration_seconds) $accentA
    Bar 770 348 $b.duration_seconds 60 'Version B' ('{0:F3} s' -f $b.duration_seconds) $accentB
    Panel 44 486 'Supported beat coverage' 'Scale: 0 to 100%; unsupported positions are omitted'
    Bar 68 571 (100*$a.supported_grid_fraction) 100 'Version A' ('{0:F2}%  ({1}/{2})' -f (100*$a.supported_grid_fraction),$a.beat_count,$a.candidate_grid_positions) $accentA
    Bar 68 659 (100*$b.supported_grid_fraction) 100 'Version B' ('{0:F2}%  ({1}/{2})' -f (100*$b.supported_grid_fraction),$b.beat_count,$b.candidate_grid_positions) $accentB
    Panel 746 486 'Longest gap between detected beats' 'Scale: 0 to 2 s; shorter is preferable for editing review'
    Bar 770 571 $a.interval_statistics.max_raw_gap_seconds 2 'Version A' ('{0:F3} s' -f $a.interval_statistics.max_raw_gap_seconds) $accentA
    Bar 770 659 $b.interval_statistics.max_raw_gap_seconds 2 'Version B' ('{0:F3} s' -f $b.interval_statistics.max_raw_gap_seconds) $accentB
    Text ('Maximum 30 fps quantization error: A {0:F2} ms, B {1:F2} ms. Candidate grids need gap review.' -f $a.max_frame_quantization_error_ms,$b.max_frame_quantization_error_ms) 44 806 21 $ink
    $selection = if ($ApprovedVersion -eq 'Pending') { 'Technical preference: B. Final song approval is pending.' } else { "Approved production song: Version $ApprovedVersion (student approval)." }
    Text $selection 44 842 23 $accentB $true
    $absolute = Join-Path (Get-Location) $Output
    [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($absolute)) | Out-Null
    $bitmap.Save($absolute,[Drawing.Imaging.ImageFormat]::Png)
} finally { $g.Dispose(); $bitmap.Dispose() }
