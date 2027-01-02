[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$InputFile,[Parameter(Mandatory=$true)][string]$OutputFile,[switch]$AudioOnly)
$ErrorActionPreference='Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
. (Join-Path $PSScriptRoot 'configure-phase4-storage.ps1')
Configure-LiatlvntStorage
. (Join-Path $PSScriptRoot 'resolve-ffmpeg.ps1')
Resolve-LiatlvntFfmpeg
$inputPath=(Resolve-Path -LiteralPath $InputFile).Path
$outputPath=[IO.Path]::GetFullPath((Join-Path $PWD $OutputFile))
if(Test-Path -LiteralPath $outputPath){throw 'Output already exists. Choose a fresh name.'}
if(-not $outputPath.StartsWith($PWD.Path+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Output must remain within project.'}
$target='loudnorm=I=-13:TP=-1.66:LRA=11'
$ErrorActionPreference='Continue'
$stats=& ffmpeg -hide_banner -nostats -i $inputPath -vn -af "$($target):print_format=json" -f null NUL 2>&1 | ForEach-Object {$_.ToString()}
$measureExit=$LASTEXITCODE
$ErrorActionPreference='Stop'
if($measureExit -ne 0){throw 'First-pass measurement failed'}
$match=[regex]::Match(($stats -join [Environment]::NewLine),'\{[^{}]+\}')
if(-not $match.Success){throw 'Loudness JSON unavailable'}
$m=$match.Value | ConvertFrom-Json
$filter="$($target):measured_I=$($m.input_i):measured_TP=$($m.input_tp):measured_LRA=$($m.input_lra):measured_thresh=$($m.input_thresh):offset=$($m.target_offset):linear=true"
$mapping=if($AudioOnly){@('-map','0:a:0')}else{@('-map','0:v:0','-map','0:a:0','-c:v','copy','-movflags','+faststart')}
& ffmpeg -hide_banner -v error -n -i $inputPath @mapping -af $filter -c:a aac -b:a 256k -ar 48000 $outputPath
if($LASTEXITCODE -ne 0){throw 'Normalization failed'}
Write-Output "Created $OutputFile"
