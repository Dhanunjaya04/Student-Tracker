@echo off
setlocal
set BACKEND_DIR=%~dp0backend
set FRONTEND_DIR=%~dp0frontend

echo Starting backend in podman container...
podman run -d --name student-tracker-backend -p 8000:8000 -v "%BACKEND_DIR%:/app" python:3.12-slim /bin/sh -c "pip install fastapi uvicorn && cd /app && python -m uvicorn main:app --port 8000"
timeout /t 5 /nobreak >nul

echo Starting frontend in podman container...
podman run -d --name student-tracker-frontend -p 5173:80 -v "%FRONTEND_DIR%:/usr/share/nginx/html" nginx:alpine

echo Backend: http://localhost:8000
echo Frontend: http://localhost:5173
endlocal