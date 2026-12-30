# Phase 1 only. Run in a normal, visible Windows PowerShell terminal.
# No installation or media acquisition. Public publication and one authorized collaborator invitation.
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
$root = (Get-Location).Path
$repository = 'liatkaf/HW5-Beat-Synced-Video'
$remoteUrl = "https://github.com/$repository.git"
$utf8 = New-Object System.Text.UTF8Encoding($false)

function Invoke-Checked {
    param([string]$Program, [string[]]$Arguments)
    $output = & $Program @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Program failed (exit $LASTEXITCODE)." }
    return $output
}
function Update-Text {
    param([string]$Path, [string]$Old, [string]$New)
    $absolute = Join-Path $root $Path
    $text = [IO.File]::ReadAllText($absolute)
    if ($text.Contains($Old)) { [IO.File]::WriteAllText($absolute, $text.Replace($Old,$New),$utf8) }
    elseif (-not $text.Contains($New)) { throw "Unexpected document state: $Path" }
}
$gh = (Get-Command gh -ErrorAction SilentlyContinue).Source
if (-not $gh) { $gh = Join-Path $env:ProgramFiles 'GitHub CLI\gh.exe' }
if (-not (Test-Path -LiteralPath $gh)) { throw 'GitHub CLI unavailable.' }
foreach ($name in @('uv','ffmpeg','ffprobe','git')) {
    if (-not (Get-Command $name -ErrorAction SilentlyContinue)) { throw "$name unavailable in this terminal." }
}
if ((Invoke-Checked git @('branch','--show-current')) -ne 'main') { throw 'Expected branch main.' }
if ((Get-FileHash check_env.py).Hash -ne 'B350BE3624FBB068578D595A3DED28EDC32FE75CFC644FBF8D6DE93ADB032952') { throw 'Original environment checker hash changed.' }
if ((Get-FileHash check_project.py).Hash -ne '014DF771A137EE1A92D862AA4F2C15B2D93952AFFA7D3566006FE328B592458C') { throw 'Original project checker hash changed.' }

# Obtain actual version lines and the authentic READY output.
$versions = @(
    (Invoke-Checked ffmpeg @('-version') | Select-Object -First 1)
    (Invoke-Checked ffprobe @('-version') | Select-Object -First 1)
    (Invoke-Checked uv @('--version') | Select-Object -First 1)
    (Invoke-Checked uv @('run','python','--version') | Select-Object -First 1)
    (Invoke-Checked git @('--version') | Select-Object -First 1)
    (Invoke-Checked $gh @('--version') | Select-Object -First 1)
)
Clear-Host
Write-Host 'LIATLVNT - lecturer environment validation'
Write-Host 'uv run check_env.py'
$readyOutput = @(Invoke-Checked uv @('run','check_env.py'))
$readyOutput | ForEach-Object { Write-Host $_ }
if (-not ($readyOutput -contains 'READY - go to step 2.')) { throw 'Original checker did not report READY.' }

Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms
# Preserve already captured evidence on a retry. Review it again before publication.
$existingScreenshot = Join-Path $root 'artifacts/env-ready.png'
$existingOutput = Join-Path $root 'artifacts/env-ready.txt'
if (Test-Path -LiteralPath $existingScreenshot) {
    if (!(Test-Path -LiteralPath $existingOutput) -or ((Get-Content -Encoding UTF8 -LiteralPath $existingOutput) -join "`n") -ne ($readyOutput -join "`n")) {
        throw 'Existing screenshot has missing or different output; preserve it and review the evidence before proceeding.'
    }
} else {
    # Capture the visible foreground terminal, not a generated image or pasted output.
    # The user must run this in a visible terminal with the checker output on screen.
    if (-not ('PhaseOneCapture' -as [type])) {
        Add-Type @'
    using System;
    using System.Runtime.InteropServices;
    public static class PhaseOneCapture {
        [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
        [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
        [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
        [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p);
    }
'@
    }
    $window = [PhaseOneCapture]::GetForegroundWindow()
    [uint32]$windowProcessId = 0
    [void][PhaseOneCapture]::GetWindowThreadProcessId($window,[ref]$windowProcessId)
    $windowProcess = Get-Process -Id $windowProcessId
    if ($windowProcess.ProcessName -notin @('WindowsTerminal','powershell','pwsh','conhost','OpenConsole')) {
        throw 'Keep the visible PowerShell terminal in the foreground and rerun.'
    }
    $rectangle = New-Object PhaseOneCapture+RECT
    if (-not [PhaseOneCapture]::GetWindowRect($window,[ref]$rectangle)) { throw 'Cannot capture terminal bounds.' }
    $bounds = [System.Drawing.Rectangle]::FromLTRB($rectangle.Left,$rectangle.Top,$rectangle.Right,$rectangle.Bottom)
    $visible = [System.Drawing.Rectangle]::Intersect($bounds,[System.Windows.Forms.SystemInformation]::VirtualScreen)
    if ($visible.Width -le 0 -or $visible.Height -le 0) { throw 'Terminal is not visible.' }
    $bitmap = New-Object System.Drawing.Bitmap($visible.Width,$visible.Height)
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
    try {
        $graphics.CopyFromScreen($visible.Location,[System.Drawing.Point]::Empty,$visible.Size)
        $bitmap.Save((Join-Path $root 'artifacts/env-ready.png'),[System.Drawing.Imaging.ImageFormat]::Png)
    } finally { $graphics.Dispose(); $bitmap.Dispose() }
}
[IO.File]::WriteAllLines((Join-Path $root 'artifacts/env-ready.txt'),$readyOutput,$utf8)
[IO.File]::WriteAllLines((Join-Path $root 'artifacts/tool-versions.txt'),$versions,$utf8)

# Public release audit. Preserve lecturer files locally, including the original checkers.
$approved = @('.gitignore','README.md','PRD.md','TASKS.md','REQUIREMENTS.md','PROMPTS.md','ai-usage.md','diagram.md','COLLABORATION.md','creative/README.md','docs/phase1-report.md','scripts/prepare-environment.ps1','scripts/publish-phase1.ps1','artifacts/.gitkeep','artifacts/env-ready.png','artifacts/env-ready.txt','artifacts/tool-versions.txt','clips/.gitkeep')
$secretPattern = '(?m)-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\bgh[pousr]_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}\b|\bsk-[A-Za-z0-9_-]{30,}\b|\bAKIA[A-Z0-9]{16}\b'
$emailPattern = '(?i)\b[A-Z0-9._%+\-]+@[A-Z0-9.\-]+\.[A-Z]{2,}\b'
$personalPathPattern = '(?i)\b[A-Z]:[\\/]Users[\\/][^\\/\s]+'
function Assert-PublicText {
    param([string]$Text, [string]$Label)
    if ($Text -match $secretPattern -or $Text -match $personalPathPattern) {
        throw "Potential credential or local personal path in $Label"
    }
    foreach ($email in [regex]::Matches($Text,$emailPattern)) {
        if ($email.Value -notmatch '(?i)@users\.noreply\.github\.com$') {
            throw "Potential personal email in $Label"
        }
    }
}

# Verify visual evidence before staging. A credential scan cannot inspect pixels.
$screenPath = Join-Path $root 'artifacts/env-ready.png'
$image = [System.Drawing.Image]::FromFile($screenPath)
try {
    if ($image.Width -lt 100 -or $image.Height -lt 100 -or $image.RawFormat.Guid -ne [System.Drawing.Imaging.ImageFormat]::Png.Guid) {
        throw 'Invalid terminal screenshot.'
    }
} finally { $image.Dispose() }
Start-Process -FilePath $screenPath
Write-Host 'Review the actual screenshot: READY output, no unrelated tabs, notifications, credentials or personal information.'
if ((Read-Host 'Type REVIEWED after visually checking the PNG for public release') -cne 'REVIEWED') {
    throw 'Screenshot review incomplete. Nothing has been published.'
}
$screenBlob = Invoke-Checked git @('hash-object','--','artifacts/env-ready.png')

# Audit every reachable local commit, including other branches and tags.
# Refuse historically tracked lecturer files, media, non-approved screenshots, symlinks and secrets.
function Assert-PublicHistory {
    $commits = @(Invoke-Checked git @('rev-list','--all'))
    foreach ($commit in $commits) {
        $metadata = (Invoke-Checked git @('show','-s','--format=%an%n%ae%n%cn%n%ce%n%B',$commit)) -join "`n"
        Assert-PublicText $metadata "commit $commit metadata"
        $tree = @(Invoke-Checked git @('ls-tree','-r','--full-tree',$commit))
        foreach ($entry in $tree) {
            if ($entry -notmatch '^(100644|100755) blob ([0-9a-f]+)\t(.+)$') { throw "Unexpected historical tree entry in $commit" }
            $blob = $Matches[2]
            $path = $Matches[3]
            if ($path -cnotin $approved) { throw "Restricted historical path in $commit : $path" }
            if ([long](Invoke-Checked git @('cat-file','-s',$blob)) -gt 10MB) { throw "Large historical blob: $path" }
            if ($path -eq 'artifacts/env-ready.png') {
                if ($blob -ne $screenBlob) { throw 'A different historical screenshot requires review before publication.' }
            } else {
                $text = (Invoke-Checked git @('cat-file','-p',$blob)) -join "`n"
                Assert-PublicText $text "$commit : $path"
            }
        }
    }
}
Assert-PublicHistory

# Confirm account and inspect target without changing an existing repository.
if ((Invoke-Checked $gh @('api','user','--jq','.login')) -cne 'liatkaf') { throw 'Authenticated GitHub login must be liatkaf.' }
if ((Invoke-Checked $gh @('api','users/greenlivnat','--jq','.login')) -cne 'greenlivnat') { throw 'Collaborator account lookup did not match greenlivnat.' }
$origins = @(Invoke-Checked git @('remote'))
if ($origins -contains 'origin') {
    $current = Invoke-Checked git @('remote','get-url','origin')
    if ($current -ne $remoteUrl) { throw 'Existing origin differs; refusing to replace it.' }
}
$previousPreference = $ErrorActionPreference
try {
    $ErrorActionPreference = 'Continue'
    $repoResult = & $gh api "repos/$repository" --jq '.visibility' 2>&1
    $repoExit = $LASTEXITCODE
} finally { $ErrorActionPreference = $previousPreference }
$repoMissing = $repoExit -ne 0
if ($repoMissing) {
    if (($repoResult | Out-String) -notmatch 'HTTP 404') { throw 'Repository lookup failed; creation was not attempted.' }
} else {
    if ($repoResult -ne 'public') { throw 'Existing repository is not public; inspect its contents and history before changing visibility.' }
    $remoteRefs = @(Invoke-Checked git @('ls-remote','--refs',$remoteUrl))
    $localHead = & git rev-parse --verify -q HEAD
    $hasHead = $LASTEXITCODE -eq 0
    if ($remoteRefs.Count -gt 0) {
        if (-not $hasHead -or $remoteRefs.Count -ne 1 -or $remoteRefs[0] -ne "$localHead`trefs/heads/main") {
            throw 'Existing remote contains history or refs differing from local HEAD; refusing to overwrite.'
        }
    }
}

# Update only verified evidence. Publication and invitation are verified after push.
Update-Text 'README.md' 'Authentic terminal screenshot and render command pending.' 'Authentic READY screenshot and [tool versions](artifacts/tool-versions.txt) captured in the normal terminal. Render command pending.

![READY terminal validation](artifacts/env-ready.png)'
Update-Text 'REQUIREMENTS.md' 'READY student-confirmed; screenshot pending' 'READY rerun, screenshot and versions captured'
Update-Text 'TASKS.md' 'Pending authentic screenshot and local/remote publication (sandbox restrictions).' 'Authentic READY screenshot and exact versions captured; public publication verification is recorded after successful push in the local audit log.'
Update-Text 'docs/phase1-report.md' 'No authentic READY screenshot has been captured yet.' 'Authentic screenshot and output captured by the normal-terminal publication script (artifacts/env-ready.png and artifacts/env-ready.txt).'
Update-Text 'docs/phase1-report.md' 'exact version pending' 'exact version captured in artifacts/tool-versions.txt'
Update-Text 'docs/phase1-report.md' 'exact versions pending' 'exact versions captured in artifacts/tool-versions.txt'

$tracked = @(Invoke-Checked git @('ls-files'))
$unexpected = @($tracked | Where-Object { $_ -cnotin $approved })
if ($unexpected.Count) { throw "Unexpected tracked or staged paths: $($unexpected -join ', ')" }
foreach ($file in $approved) {
    if (-not (Test-Path -LiteralPath $file -PathType Leaf)) { throw "Missing approved file: $file" }
    $item = Get-Item -LiteralPath $file
    if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw "Linked file: $file" }
    if ($item.Length -gt 10MB) { throw "Unexpected size: $file" }
    if ($file -ne 'artifacts/env-ready.png') {
        Assert-PublicText ([IO.File]::ReadAllText((Join-Path $root $file))) $file
    }
}
Invoke-Checked git (@('add','--') + $approved) | Out-Null
$staged = @(Invoke-Checked git @('diff','--cached','--name-only'))
if (@($staged | Where-Object { $_ -cnotin $approved }).Count) { throw 'Unexpected staged files.' }
Invoke-Checked git @('diff','--cached','--check') | Out-Null
if ($staged.Count) {
    Invoke-Checked git @('-c','user.name=Liat Kafezider','-c','user.email=293638322+liatkaf@users.noreply.github.com','commit','-m','Initialize LIATLVNT Phase 1 and capture READY evidence') | Write-Host
}
Assert-PublicHistory

# Create only after all public audit checks pass. Never force-push.
if ($repoMissing) {
    Invoke-Checked $gh @('repo','create',$repository,'--public') | Write-Host
}
if ((Invoke-Checked $gh @('api',"repos/$repository",'--jq','.visibility')) -ne 'public') { throw 'Repository visibility is not public.' }
if ($origins -notcontains 'origin') { Invoke-Checked git @('remote','add','origin',$remoteUrl) | Out-Null }
Invoke-Checked git @('-c','remote.origin.mirror=false','push','--no-follow-tags','-u','origin','refs/heads/main:refs/heads/main') | Write-Host
$head = Invoke-Checked git @('rev-parse','HEAD')
$remoteHead = Invoke-Checked git @('ls-remote','origin','refs/heads/main')
$visibility = Invoke-Checked $gh @('api',"repos/$repository",'--jq','.visibility')
if ($remoteHead -ne "$head`trefs/heads/main" -or $visibility -ne 'public') { throw 'Remote verification failed.' }

# Independent anonymous HTTPS requests: no credential, token, or Authorization header.
$headers = @{ Accept = 'application/vnd.github+json'; 'User-Agent' = 'LIATLVNT-public-verification' }
$anonymousRepo = Invoke-RestMethod -UseBasicParsing -Method Get -Uri "https://api.github.com/repos/$repository" -Headers $headers
$anonymousCommit = Invoke-RestMethod -UseBasicParsing -Method Get -Uri "https://api.github.com/repos/$repository/commits/main" -Headers $headers
if ($anonymousRepo.visibility -ne 'public' -or $anonymousRepo.full_name -ne $repository -or $anonymousCommit.sha -ne $head) {
    throw 'Anonymous repository or commit verification failed.'
}

# Student explicitly authorized an invitation to this exact GitHub account.
# PUT permission=push is the REST API role for write access.
Invoke-Checked $gh @('api','--method','PUT',"repos/$repository/collaborators/greenlivnat",'-f','permission=push') | Out-Null
$pending = @(Invoke-Checked $gh @('api','--paginate',"repos/$repository/invitations",'--jq','.[] | select(.invitee.login == "greenlivnat") | .permissions'))
if ($pending -contains 'write' -or $pending -contains 'push') {
    $collaboration = 'Write invitation pending acceptance'
} else {
    $permission = Invoke-Checked $gh @('api',"repos/$repository/collaborators/greenlivnat/permission",'--jq','.permission')
    if ($permission -ne 'write' -and $permission -ne 'push') { throw 'Write access or pending write invitation could not be verified.' }
    $collaboration = 'Write access verified'
}
$dirty = @(Invoke-Checked git @('status','--porcelain'))
if ($dirty.Count) { Write-Warning 'Untracked or modified files remain; review git status.' }
$audit = @("Repository: $repository","Visibility: $visibility","Local HEAD: $head","Remote main: $remoteHead","Anonymous main: $($anonymousCommit.sha)","Collaborator greenlivnat: $collaboration","Verified: $(Get-Date -Format o)","Approved files: $($approved -join ', ')")
[IO.File]::WriteAllLines((Join-Path $root 'artifacts/phase1-publication.local.txt'),$audit,$utf8)
$audit | Write-Host
Write-Host 'Phase 1 public publication verified. Phase 2 awaits Livnat.'
