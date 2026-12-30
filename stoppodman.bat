@echo off
setlocal
echo Stopping podman containers...
podman rm -f student-tracker-backend >nul 2>&1
podman rm -f student-tracker-frontend >nul 2>&1
echo Backend stopped
echo Frontend stopped
endlocal