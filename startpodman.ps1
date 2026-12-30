# Self-elevate to Administrator
if (-not ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Start-Process powershell.exe "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`"" -Verb RunAs
    exit
}
$root = Split-Path -Parent $PSCommandPath
$backendDir = Join-Path $root "backend"
$frontendDir = Join-Path $root "frontend"
Write-Host "Starting backend in podman container..."
podman run -d --name student-tracker-backend -p 8000:8000 -v "${backendDir}:/app" python:3.12-slim /bin/sh -c "pip install fastapi uvicorn && cd /app && python -m uvicorn main:app --port 8000"
Start-Sleep -Seconds 5
Write-Host "Starting frontend in podman container..."
podman run -d --name student-tracker-frontend -p 5173:80 -v "${frontendDir}:/usr/share/nginx/html" nginx:alpine
Write-Host "Backend: http://localhost:8000"
Write-Host "Frontend: http://localhost:5173"