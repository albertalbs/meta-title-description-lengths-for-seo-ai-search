<#
  One-line installer for the meta-title-description-sop agent skill (Windows).

  Run it in PowerShell:
    irm https://raw.githubusercontent.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/main/install.ps1 | iex

  Or download it first, read it, then run:
    powershell -ExecutionPolicy Bypass -File install.ps1

  What it does
    1. Gets the skill folder: from this repository if you run the script inside a clone,
       otherwise from the GitHub archive (main branch, or a release tag with -Ref).
    2. Copies it into the global skills folder of every AI tool it finds on this computer:
         Claude Code        ~\.claude\skills          (Cursor and OpenCode read it too)
         Codex, Gemini CLI  ~\.agents\skills          (Cursor and OpenCode read it too)
         Antigravity        ~\.gemini\config\skills
         GitHub Copilot     ~\.copilot\skills
         Cursor             ~\.cursor\skills           (only if neither shared folder was used)
         OpenCode           ~\.config\opencode\skills  (only if neither shared folder was used)
       If it finds none of these tools, it installs to ~\.claude\skills and ~\.agents\skills.
    3. Replaces only an older copy of this one skill folder. Nothing else is touched.

  Options
    -Tools claude,agents,antigravity,copilot,cursor,opencode   install to these only
    -Ref v1.0.0                                                install a release tag instead of main
    -Source <folder>                                           install from a local skill folder

  Claude.ai and ChatGPT cannot be scripted: upload the release ZIP in their settings (see INSTALL.md).

  Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips). License: Apache 2.0.
#>
[CmdletBinding()]
param(
  [string[]]$Tools = @(),
  [string]$Ref = 'main',
  [string]$Source = '',
  [string]$ArchiveUrl = '',
  [string]$HomeDir = $HOME
)

$Skill = 'meta-title-description-sop'
$Repo = 'albertalbs/meta-title-description-lengths-for-seo-ai-search'

function Write-Step($text) { Write-Host "  $text" }

# ---- 1. find the skill folder
$tmp = $null
if (-not $Source) {
  $here = if ($PSScriptRoot) { $PSScriptRoot } else { '' }
  $local = if ($here) { Join-Path $here "skill\$Skill" } else { '' }
  if ($local -and (Test-Path (Join-Path $local 'SKILL.md'))) {
    $Source = $local
  } else {
    if (-not $ArchiveUrl) {
      $kind = if ($Ref -eq 'main') { 'heads' } else { 'tags' }
      $ArchiveUrl = "https://github.com/$Repo/archive/refs/$kind/$Ref.zip"
    }
    $tmp = Join-Path ([IO.Path]::GetTempPath()) ("skill-install-" + [guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Force $tmp | Out-Null
    $zip = Join-Path $tmp 'repo.zip'
    Write-Host "Downloading $ArchiveUrl"
    try { [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12 } catch { }
    Invoke-WebRequest -Uri $ArchiveUrl -OutFile $zip -UseBasicParsing -ErrorAction Stop
    Expand-Archive -Path $zip -DestinationPath $tmp -Force -ErrorAction Stop
    $found = Get-ChildItem -Path $tmp -Directory -Recurse |
      Where-Object { $_.Name -eq $Skill -and (Test-Path (Join-Path $_.FullName 'SKILL.md')) } |
      Select-Object -First 1
    if (-not $found) { throw "Could not find $Skill\SKILL.md in the download." }
    $Source = $found.FullName
  }
}
if (-not (Test-Path (Join-Path $Source 'SKILL.md'))) { throw "No SKILL.md in $Source" }

# ---- 2. pick the target folders
$all = [ordered]@{
  claude      = Join-Path $HomeDir '.claude\skills'
  agents      = Join-Path $HomeDir '.agents\skills'
  antigravity = Join-Path $HomeDir '.gemini\config\skills'
  copilot     = Join-Path $HomeDir '.copilot\skills'
  cursor      = Join-Path $HomeDir '.cursor\skills'
  opencode    = Join-Path $HomeDir '.config\opencode\skills'
}
$has = {
  param($p) Test-Path (Join-Path $HomeDir $p)
}
$pick = @()
if ($Tools.Count -gt 0) {
  foreach ($t in ($Tools -join ',').Split(',')) {
    $k = $t.Trim().ToLower()
    if ($k -and -not $all.Contains($k)) { throw "Unknown tool '$k'. Use: $($all.Keys -join ', ')" }
    if ($k) { $pick += $k }
  }
} else {
  if (& $has '.claude') { $pick += 'claude' }
  if ((& $has '.codex') -or (& $has '.agents') -or (& $has '.gemini\settings.json') -or (& $has '.gemini\skills')) { $pick += 'agents' }
  if ((& $has '.gemini\antigravity') -or (& $has '.gemini\config')) { $pick += 'antigravity' }
  if (& $has '.copilot') { $pick += 'copilot' }
  $shared = ($pick -contains 'claude') -or ($pick -contains 'agents')
  if ((& $has '.cursor') -and -not $shared) { $pick += 'cursor' }
  if ((& $has '.config\opencode') -and -not $shared) { $pick += 'opencode' }
  if ($pick.Count -eq 0) { $pick = @('claude', 'agents') }
}

# ---- 3. copy
Write-Host "Installing the $Skill skill"
foreach ($k in ($pick | Select-Object -Unique)) {
  $dir = $all[$k]
  $dest = Join-Path $dir $Skill
  New-Item -ItemType Directory -Force $dir | Out-Null
  if ((Split-Path $dest -Leaf) -eq $Skill -and (Test-Path $dest)) { Remove-Item -Recurse -Force $dest }
  Copy-Item -Recurse -Force $Source $dest -ErrorAction Stop
  Write-Step ("{0,-12} {1}" -f $k, $dest)
}
if ($tmp) { Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue }

$py = Get-Command py -ErrorAction SilentlyContinue
if (-not $py) { $py = Get-Command python -ErrorAction SilentlyContinue }
if (-not $py) { Write-Host "Note: Python 3 was not found. The writing rules work without it; the check and audit scripts need it (python.org)." }

Write-Host "Done. Restart your AI tools, then ask: Write a meta title and meta description for <your URL>, then check them."
Write-Host "Claude.ai and ChatGPT: upload the release ZIP in their settings (INSTALL.md has the steps)."
