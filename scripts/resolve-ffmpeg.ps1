# Existing-installation resolver. Dot-source this file and call Resolve-LiatlvntFfmpeg.
function Resolve-LiatlvntFfmpeg {
    [CmdletBinding()]
    param()
    $localBin = Join-Path (Split-Path -Parent $PSScriptRoot) 'work\tools\ffmpeg'
    if ((Test-Path -LiteralPath (Join-Path $localBin 'ffmpeg.exe')) -and
        (Test-Path -LiteralPath (Join-Path $localBin 'ffprobe.exe'))) {
        $env:Path = "$localBin;$env:Path"
    }
    $ffmpeg = Get-Command ffmpeg -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    $ffprobe = Get-Command ffprobe -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $ffmpeg -or -not $ffprobe) {
        $packageRoot = Join-Path $env:LOCALAPPDATA 'Microsoft\WinGet\Packages'
        $roots = @(Get-ChildItem -LiteralPath $packageRoot -Directory -Filter 'Gyan.FFmpeg*' -ErrorAction SilentlyContinue)
        $candidateBins = @()
        foreach ($root in $roots) {
            $builds = @(Get-ChildItem -LiteralPath $root.FullName -Directory -ErrorAction Stop |
                Where-Object Name -Like 'ffmpeg-*' | Sort-Object LastWriteTime -Descending)
            foreach ($build in $builds) { $candidateBins += Join-Path $build.FullName 'bin' }
        }
        foreach ($bin in $candidateBins) {
            if ((Test-Path -LiteralPath (Join-Path $bin 'ffmpeg.exe') -PathType Leaf -ErrorAction Stop) -and
                (Test-Path -LiteralPath (Join-Path $bin 'ffprobe.exe') -PathType Leaf -ErrorAction Stop)) {
                $env:Path = "$bin;$env:Path"
                break
            }
        }
        $ffmpeg = Get-Command ffmpeg -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
        $ffprobe = Get-Command ffprobe -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    }
    if (-not $ffmpeg -or -not $ffprobe) { throw 'Existing FFmpeg installation is not accessible in this process. No installation was attempted.' }
    $ffmpegVersion = & $ffmpeg.Source -version
    if ($LASTEXITCODE -ne 0) { throw 'Existing FFmpeg executable failed.' }
    $ffprobeVersion = & $ffprobe.Source -version
    if ($LASTEXITCODE -ne 0) { throw 'Existing FFprobe executable failed.' }
    Write-Host $ffmpegVersion[0]
    Write-Host $ffprobeVersion[0]
}
