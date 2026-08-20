param(
    [string]$TargetRoot
)

$sourceRoot = Split-Path -Parent $PSScriptRoot
if (-not $TargetRoot) {
    $TargetRoot = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $env:USERPROFILE '.codex\skills' }
}
$destination = Join-Path $TargetRoot 'morse-architecture-analysis-diagrams'

if ((Resolve-Path -LiteralPath $sourceRoot).Path -eq (Resolve-Path -LiteralPath $destination -ErrorAction SilentlyContinue).Path) {
    Write-Host 'This repository is already installed at the requested destination.'
    exit 0
}

New-Item -ItemType Directory -Force -Path $destination | Out-Null
Get-ChildItem -LiteralPath $sourceRoot -Force | Where-Object {
    $_.Name -notin @('.git', '.github', 'tests', 'examples', 'README.md', 'LICENSE', '.gitignore')
} | Copy-Item -Destination $destination -Recurse -Force

$requiredResources = @(
    'SKILL.md',
    'CLAUDE.md',
    'agents\openai.yaml',
    'references\project-workflow.md',
    'references\reverse-workflow.md',
    'references\visual-master.md',
    'references\prompt-library\catalog.psv',
    'references\prompt-library\mothers',
    'references\prompt-library\preview_images'
)
$missingResources = @($requiredResources | Where-Object {
    -not (Test-Path -LiteralPath (Join-Path $destination $_))
})
if ($missingResources.Count -gt 0) {
    throw "Skill installation incomplete. Missing bundled resources under $destination : $($missingResources -join ', ')"
}
$python = Get-Command python.exe -CommandType Application -All -ErrorAction SilentlyContinue |
    Where-Object { $_.Source -and (Test-Path -LiteralPath $_.Source -PathType Leaf) } |
    Select-Object -First 1
if ($python) {
    & $python.Source (Join-Path $destination 'scripts\quick_validate.py')
    if ($LASTEXITCODE -ne 0) {
        throw "Skill installation validation failed under $destination"
    }
}
Write-Host "Installed and validated at $destination"
