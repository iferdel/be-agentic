<#
.SYNOPSIS
  Copies the context templates into a folder and prints a prompt for filling them in.

.PARAMETER TargetDir
  Where to write the templates. Must not exist yet.

.PARAMETER Full
  Copy all 18 files instead of the 6 core ones.

.PARAMETER Run
  An agent command to start instead of printing the prompt. The prompt is passed
  as its last argument. The command is split on spaces.

.EXAMPLE
  .\init-context.ps1
  .\init-context.ps1 -Run "claude"
  .\init-context.ps1 -Full -Run "copilot -i" .\context
#>
[CmdletBinding()]
param(
    [Parameter(Position = 0)][string]$TargetDir = "./docs/context",
    [switch]$Full,
    [string]$Run
)

$ErrorActionPreference = "Stop"

function Fail([string]$Message, [int]$Code) {
    [Console]::Error.WriteLine("init-context: $Message")
    exit $Code
}

$agent = @()
if ($PSBoundParameters.ContainsKey('Run')) {
    $agent = @($Run -split '\s+' | Where-Object { $_ })
    if ($agent.Count -eq 0) { Fail "-Run needs a command" 2 }
    if (-not (Get-Command $agent[0] -ErrorAction SilentlyContinue)) { Fail "command not found: $Run" 2 }
}

if (Test-Path -LiteralPath $TargetDir) {
    Fail "$TargetDir already exists; nothing was changed" 1
}

New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
$sets = @("core")
if ($Full) { $sets += "extra" }
foreach ($set in $sets) {
    Get-ChildItem -LiteralPath (Join-Path (Join-Path $PSScriptRoot "template") $set) |
        Copy-Item -Destination $TargetDir
}

$prompt = (Get-Content -LiteralPath (Join-Path $PSScriptRoot "prompt.txt") -Raw).Trim()
$prompt = $prompt.Replace("{{TARGET}}", $TargetDir)

Write-Output "init-context: templates written to $TargetDir"
if ($agent.Count -gt 0) {
    $command = $agent[0]
    # One array, splatted: Windows PowerShell can split a trailing argument on spaces.
    $agentArgs = @($agent | Select-Object -Skip 1) + $prompt
    & $command @agentArgs
    exit $LASTEXITCODE
}
Write-Output ""
Write-Output "Give this prompt to your agent, in this repo:"
Write-Output ""
Write-Output $prompt
