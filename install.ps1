[CmdletBinding(SupportsShouldProcess)]
param([string]$Destination, [switch]$DryRun)
$ErrorActionPreference = 'Stop'
if (-not $Destination) {
    $codexRoot = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE '.codex' }
    $Destination = Join-Path $codexRoot 'skills'
}
$resolvedDestination = [IO.Path]::GetFullPath($Destination)
$sourceRoot = Join-Path $PSScriptRoot 'skills'
$modules = Get-ChildItem -LiteralPath $sourceRoot -Directory | Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md') }
foreach ($module in $modules) {
    $target = Join-Path $resolvedDestination $module.Name
    if (Test-Path -LiteralPath $target) { Write-Output "SKIP existing: $($module.Name)"; continue }
    if ($module.Name -eq 'imagegen') {
        $systemSkill = Join-Path (Split-Path $resolvedDestination -Parent) 'skills\.system\imagegen\SKILL.md'
        if (Test-Path -LiteralPath $systemSkill) { Write-Output 'SKIP built-in: imagegen'; continue }
    }
    if ($DryRun) { Write-Output "WOULD INSTALL: $($module.Name) -> $target"; continue }
    if ($PSCmdlet.ShouldProcess($target, 'Install skill without replacing existing files')) {
        New-Item -ItemType Directory -Path $resolvedDestination -Force | Out-Null
        Copy-Item -LiteralPath $module.FullName -Destination $target -Recurse
        Write-Output "INSTALLED: $($module.Name)"
    }
}
Write-Output 'Product Design is an external plugin dependency; install/enable it in the host app.'
