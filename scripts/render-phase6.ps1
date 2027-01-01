[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$Timeline,[Parameter(Mandatory=$true)][string]$Output)
$ErrorActionPreference='Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
. (Join-Path $PSScriptRoot 'configure-phase4-storage.ps1')
Configure-LiatlvntStorage
. (Join-Path $PSScriptRoot 'resolve-ffmpeg.ps1')
Resolve-LiatlvntFfmpeg
$env:PYTHONPATH="$PWD\work\tools\phase6-packages;$PWD\work\tools\python-packages"
$env:PYTHONUTF8='1'
Invoke-LiatlvntPython scripts/render_phase6.py --timeline $Timeline --output $Output
if($LASTEXITCODE -ne 0){throw 'Storyboard render failed; existing assets retained.'}