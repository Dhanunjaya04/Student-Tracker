STUDENT TRACKER - BACKEND ACCESS TROUBLESHOOTING
================================================

PROBLEM: Cannot open http://localhost:8000 or get "Failed to fetch"

CAUSES & FIXES:

1. BACKEND NOT RUNNING
   FIX: You must start the backend server first
   - Open PowerShell
   - Run: cd /c/Users/rvnre/OneDrive/Documents/GitHub/keerthana1/Student-Tracker/backend
   - Run: python -m uvicorn main:app --port 8000
   - LOOK FOR: "INFO: Started server process" + "INFO: Application startup complete"
   - If errors appear, copy the full output and I'll fix it

2. PORT 8000 ALREADY IN USE
   FIX: Kill existing processes and restart
   - In PowerShell: taskkill /F /IM python.exe
   - Then restart: python -m uvicorn main:app --port 8000

3. RUN.BAT NOT EXECUTED
   FIX: Use the batch file
   - Navigate to: /c/Users/rvnre/OneDrive/Documents/GitHub/keerthana1/Student-Tracker/
   - Double-click: run.bat
   - OR: Run: .\run.bat in PowerShell
   - This starts BOTH servers automatically

4. BROWSER CACHE/COOKIES
   FIX: Refresh the page (F5) or open Incognito/Private window
   - URL: http://localhost:5173 (frontend)
   - URL: http://localhost:8000/healthz (backend health check)

5. FIREWALL BLOCKING
   FIX: Allow python/uvicorn through firewall
   - Or use: start-powershell -Command "cd backend; python -m uvicorn main:app --port 8000"

DIAGNOSTIC STEPS:

STEP A: Test backend directly
  1. Open PowerShell
  2. Run: cd /c/Users/rvnre/OneDrive/Documents/GitHub/keerthana1/Student-Tracker/backend
  3. Run: python -m uvicorn main:app --port 8000
  4. In ANOTHER tab: curl -s http://localhost:8000/healthz
  5. EXPECT: {"status":"ok"}
  6. If NOT {status":"ok"}, copy the output and I'll fix it

STEP B: Test frontend after backend is running
  1. Backend must be running (Step A shows {"status":"ok"})
  2. Open browser to: http://localhost:5173
  3. You should see the Student Tracker UI
  4. If "Failed to fetch": Check that Step A succeeded first

STEP C: Use run.bat (recommended)
  1. cd /c/Users/rvnre/OneDrive/Documents/GitHub/keerthana1/Student-Tracker
  2. Double-click run.bat
  3. Wait 10 seconds
  4. Browser opens automatically to http://localhost:5173
  5. Both servers running in background

QUICK VERIFICATION:
  After running backend, visit:
  http://localhost:8000/healthz
  
  Should show: {"status":"ok"}
  
  If you get connection refused or other error, the backend isn't properly running.

AFTER BACKEND IS RUNNING:
  - Backend URLs work: http://localhost:8000/...
  - Frontend URLs work: http://localhost:5173
  - API calls work from frontend to backend
  - Register/Login work

If you still can't access, copy the EXACT error message you see and I'll fix it specifically.