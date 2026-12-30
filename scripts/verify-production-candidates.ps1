# Optional direct FFmpeg/uv cross-check in the normal Windows terminal.
# Analyzes both source candidates locally. Does not select a production track.
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
$sources = @(
    @{ Version='A'; File='song_A_Livnat_108BPM.mp3.mp3'; Hash='A3879A4F78A8C5DDE16701F723A89CEEC0E32BCE04E85BCCEB6EA3B848A08FBE' },
    @{ Version='B'; File='song_B_Liat_120BPM.mp3.mp3'; Hash='91DCC65A90A20ADAEFECB7453FE929384674003469700DF8658060EA5C1FB656' }
)
foreach ($tool in @('ffmpeg','ffprobe','uv')) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) { throw "$tool is not accessible in this terminal." }
}
foreach ($source in $sources) {
    if ((Get-FileHash -LiteralPath $source.File).Hash -ne $source.Hash) { throw "Source hash mismatch: $($source.File)" }
}
$directory = Join-Path 'work/phase2b' ('ffmpeg-verify-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
foreach ($source in $sources) {
    $out = Join-Path $directory $source.Version
    if (Test-Path -LiteralPath $out) { throw "Output already exists: $out" }
    New-Item -ItemType Directory -Path $out | Out-Null
    $probe = & ffprobe -v error -show_entries 'format=duration,format_name:stream=codec_type,codec_name,sample_rate,channels' -of json $source.File
    if ($LASTEXITCODE -ne 0) { throw "FFprobe failed: $($source.File)" }
    $probe | Set-Content -LiteralPath (Join-Path $out 'ffprobe.json') -Encoding UTF8
    & ffmpeg -v error -xerror -nostdin -i $source.File -map '0:a:0' -f null -
    if ($LASTEXITCODE -ne 0) { throw "Full FFmpeg decode failed: $($source.File)" }
    & uv run scripts/analyze_audio.py $source.File --output-dir $out --click-track (Join-Path $out 'click-track.wav') --fps 30 --candidate-review
    if ($LASTEXITCODE -ne 0) { throw "Candidate analysis failed: $($source.File)" }
    if ((Get-FileHash -LiteralPath $source.File).Hash -ne $source.Hash) { throw 'Original changed unexpectedly.' }
}
Write-Host "Direct-decoder cross-check completed under $directory. Review both candidates; no production track was selected."
