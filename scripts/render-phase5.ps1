[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$Timeline,[Parameter(Mandatory=$true)][string]$Output)
$ErrorActionPreference='Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
. (Join-Path $PSScriptRoot 'configure-phase4-storage.ps1')
Configure-LiatlvntStorage
. (Join-Path $PSScriptRoot 'resolve-ffmpeg.ps1')
Resolve-LiatlvntFfmpeg
$env:PYTHONUTF8='1'
Invoke-LiatlvntPython scripts/render_phase5.py --timeline $Timeline --output $Output
if($LASTEXITCODE -ne 0){throw 'Phase 5 render failed; existing files retained.'}