STUDENT TRACKER - RUNNING INSTRUCTIONS
=======================================

PROBLEM: "Failed to fetch" error when clicking Register

SOLUTION: Follow these steps EXACTLY:

STEP 1: Start the Backend
  1. Open PowerShell
  2. Run: cd /c/Users/rvnre/OneDrive/Documents/GitHub/keerthana1/Student-Tracker/backend
  3. Run: python -m uvicorn main:app --port 8000
  4. EXPECTED: You should see:
     INFO: Started server process [xxx]
     INFO: Application startup complete.
     (If you don't see this, something is wrong with the backend)

STEP 2: Start the Frontend
  1. Open a SEPARATE PowerShell window
  2. Run: cd /c/Users/rvnre/OneDrive/Documents/GitHub/keerthana1/Student-Tracker/frontend
  3. Run: python -m http.server 5173
  4. (This runs silently - don't worry if you see no output)

STEP 3: Open the Browser
  1. Go to: http://localhost:5173
  2. You should see the Student Tracker login/Register page

STEP 4: Click Register
  1. Enter email: test@test.com
  2. Enter password: pass
  3. Click the BLUE "Register" button
  4. EXPECTED RESULTS:
     - SUCCESS: Yellow box appears at top saying "Registered successfully!"
        - The app automatically logs you in
        - You see subjects/plan view
     - ERROR: Yellow box shows message like "Register error: <details>"
       - Copy the exact message and I'll fix it

TROUBLESHOOTING:
- If button doesn't react at all: Make sure STEP 1 completed (you saw the uvicorn messages)
- If you get "Failed to fetch": Make sure both STEP 1 and STEP 2 are done BEFORE opening the browser
- If port 8000 or 5173 is busy: Kill existing processes and use different ports
- If you already registered before: Use the LOGIN button instead, or use different email

QUICK LAUNCH (one command):
  Double-click: /c/Users/rvnre/OneDrive/Documents/GitHub/keerthana1/Student-Tracker/run.bat
  This starts BOTH servers and opens the browser automatically.

FILES MODIFIED:
  - backend/main.py: Added SHA256 password hashing, detail field in responses
  - frontend/index.html: Improved error messages, always-visible auth area