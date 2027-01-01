# Keep production writes under the current project, including after a drive migration.
function Configure-LiatlvntStorage {
    $project = Split-Path -Parent $PSScriptRoot
    $work = Join-Path $project 'work'
    foreach ($folder in @('tmp','uv-cache','uv-python','pip-cache','tools')) {
        New-Item -ItemType Directory -Force -Path (Join-Path $work $folder) | Out-Null
    }
    $env:TEMP = Join-Path $work 'tmp'
    $env:TMP = $env:TEMP
    $env:UV_CACHE_DIR = Join-Path $work 'uv-cache'
    $env:UV_PYTHON_INSTALL_DIR = Join-Path $work 'uv-python'
    $env:PIP_CACHE_DIR = Join-Path $work 'pip-cache'
    $env:UV_PROJECT_ENVIRONMENT = Join-Path $work 'venv'
    $env:PYTHONDONTWRITEBYTECODE = '1'
    $packages = Join-Path $work 'tools\python-packages'
    if (Test-Path -LiteralPath $packages) { $env:PYTHONPATH = $packages }
    $localPython = Join-Path $work 'tools\python\python.exe'
    if (-not $env:LIATLVNT_PYTHON -and (Test-Path -LiteralPath $localPython)) {
        $env:LIATLVNT_PYTHON = $localPython
    }
}

function Invoke-LiatlvntPython {
    if ($env:LIATLVNT_PYTHON) {
        $pythonArgs = @($args)
        if ($pythonArgs[0] -eq 'python') { $pythonArgs = $pythonArgs[1..($pythonArgs.Count-1)] }
        & $env:LIATLVNT_PYTHON @pythonArgs
    } else {
        & uv run @args
    }
}
