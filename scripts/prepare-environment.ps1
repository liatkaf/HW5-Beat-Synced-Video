# Run from an ordinary Windows PowerShell terminal as the project owner.
param([switch]$InstallMissing)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User') + ';' + $env:Path
$ghDir = Join-Path $env:ProgramFiles 'GitHub CLI'
if (Test-Path (Join-Path $ghDir 'gh.exe')) { $env:Path += ";$ghDir" }
$packages = [ordered]@{ffmpeg='Gyan.FFmpeg'; uv='astral-sh.uv'; git='Git.Git'; gh='GitHub.cli'}
foreach ($tool in $packages.Keys) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
        if (-not $InstallMissing) { throw "$tool missing; rerun with -InstallMissing if needed" }
        winget install --id $packages[$tool] --exact --accept-package-agreements --accept-source-agreements
        if ($LASTEXITCODE -ne 0) { throw "Installation failed: $tool" }
    }
}
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User') + ';' + $env:Path
foreach ($tool in @('ffmpeg','ffprobe','git','gh','uv')) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) { throw "$tool missing; open a new terminal and rerun" }
    if ($tool -in @('ffmpeg','ffprobe')) { & $tool -version | Select-Object -First 1 }
    else { & $tool --version | Select-Object -First 1 }
    if ($LASTEXITCODE -ne 0) { throw "Version check failed: $tool" }
}
uv run --python 3.11 python --version
if ($LASTEXITCODE -ne 0) { throw 'Python check failed' }
uv run check_env.py
if ($LASTEXITCODE -ne 0) { throw 'Lecturer checker did not pass' }
Write-Host 'Capture genuine READY output for artifacts/env-ready.png.'
