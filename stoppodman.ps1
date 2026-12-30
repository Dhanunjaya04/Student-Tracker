# Self-elevate to Administrator
if (-not ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Start-Process powershell.exe "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`"" -Verb RunAs
    exit
}
Write-Host "Stopping podman containers..."
podman rm -f student-tracker-backend 2>$null
podman rm -f student-tracker-frontend 2>$null
Write-Host "Backend stopped"
Write-Host "Frontend stopped"