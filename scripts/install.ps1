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

Write-Host "Installed to $destination"
