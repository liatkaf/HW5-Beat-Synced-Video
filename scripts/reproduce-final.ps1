[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$CinematicOutput,[Parameter(Mandatory=$true)][string]$FinalOutput)
$ErrorActionPreference='Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
foreach($name in @($CinematicOutput,$FinalOutput)){
    if(Test-Path -LiteralPath $name){throw "Output already exists: $name"}
}
if($CinematicOutput -eq $FinalOutput){throw 'Choose distinct output names.'}
& (Join-Path $PSScriptRoot 'render-cinematic.ps1') -Timeline timeline-cinematic.json -Output $CinematicOutput
if($LASTEXITCODE -ne 0){throw 'Cinematic rendering failed'}
& (Join-Path $PSScriptRoot 'normalize-final-audio.ps1') -InputFile $CinematicOutput -OutputFile $FinalOutput
if($LASTEXITCODE -ne 0){throw 'Normalization failed'}
