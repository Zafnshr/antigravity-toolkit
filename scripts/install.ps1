param([string]$TargetProject = "")
$Root = Split-Path -Parent $PSScriptRoot
if ($TargetProject) {
  $dst = Join-Path $TargetProject ".agents\skills"
  New-Item -ItemType Directory -Force -Path $dst | Out-Null
  Copy-Item "$Root\.agents\skills\*" $dst -Recurse -Force
  Write-Host "Copied all skills to $dst"
} else {
  $dst = "$env:USERPROFILE\.gemini\config\skills"
  New-Item -ItemType Directory -Force -Path $dst | Out-Null
  Copy-Item "$Root\.agents\skills\*" $dst -Recurse -Force
  Write-Host "Synced all skills to $dst"
}
