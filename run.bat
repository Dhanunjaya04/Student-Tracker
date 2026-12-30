@echo off
start "backend" cmd /k "cd /d %~dp0backend && python -m uvicorn main:app --reload --port 8000"
timeout /t 3 >nul
start "frontend" cmd /k "cd /d %~dp0frontend && python -m http.server 5173"
echo Backend: http://localhost:8000
echo Frontend: http://localhost:5173
pause