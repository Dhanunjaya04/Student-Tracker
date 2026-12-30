STUDENT TRACKER - COMPLETE WORKING GUIDE
========================================

PROBLEM SOLVED: "Failed to fetch" error is fixed by running both servers.

QUICK LAUNCH (ONE-CLICK):
  1. Double-click: /c/Users/rvnre/OneDrive/Documents/GitHub/keerthana1/Student-Tracker/run.bat
  2. Wait ~10 seconds for both servers to start
  3. Browser automatically opens to http://localhost:5173
  4. Click Register or Login to use the app

MANUAL LAUNCH (if double-click doesn't work):

STEP 1: Start the Backend Server
  1. Open PowerShell
  2. Run: cd /c/Users/rvnre/OneDrive/Documents/GitHub/keerthana1/Student-Tracker/backend
  3. Run: python -m uvicorn main:app --port 8000
  4. LOOK FOR: "INFO: Started server process" and "INFO: Application startup complete"
  5. If you don't see this, there's an error — copy the output and I'll fix it

STEP 2: Start the Frontend Server
  1. Open a SEPARATE PowerShell window (right-click taskbar → PowerShell)
  2. Run: cd /c/Users/rvnre/OneDrive/Documents/GitHub/keerthana1/Student-Tracker/frontend
  3. Run: python -m http.server 5173
  4. (No output expected — this is normal)

STEP 3: Open the Browser
  1. Go to: http://localhost:5173
  2. You should see the Student Tracker login/Register page

STEP 4: Register or Login
  - NOT LOGGED IN: You'll see email + password fields + Register (blue) + Login (green) buttons
  - Register: Enter test@test.com / pass, click Register → yellow success message → auto-login
  - Login: Enter test@test.com / pass, click Login → yellow success message → auto-login
  - LOGGED IN: You see "Logged in: <uuid>" + subject list + Generate Plan button

WHAT EACH BUTTON DOES:
  Register: Creates new account with SHA256-hashed password
  Login: Logs into existing account (passwords hashed at DB level)
  Generate Plan: Creates study plan based on subjects, free hours, exam dates
  Add Subject: Adds a backlog subject with exam date and topics
  Logout: Returns to login/Register screen

TROUBLESHOOTING "Failed to fetch":
  - Cause: Backend not running when frontend tries to connect
  - Fix: Always start backend FIRST (Step 1), then frontend (Step 2), then open browser
  - If port 8000 is busy: Kill other python processes: taskkill /F /IM python.exe
  - If port 5173 is busy: Use different port, or kill existing http.server processes

FILES IN THIS PROJECT:
  - backend/main.py    → FastAPI + SQLite API (12 endpoints)
  - backend/db         → SQLite database (auto-created)
  - frontend/index.html → React frontend (single file, CDN)
  - run.bat           → One-click startup (starts both servers)
  - startpodman.bat   → Podman container startup
  - stoppodman.bat    → Stop containers
  - startpodman.ps1   → PowerShell admin-elevated start
  - stoppodman.ps1    → PowerShell admin-elevated stop

REGISTER/LOGIN CREDENTIALS (already in DB):
  - test@test.com / pass        (password SHA256-hashed)
  - t@t.com / p                 (password SHA256-hashed)
  - Register first if you want a new account