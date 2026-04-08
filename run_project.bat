@echo off
echo Starting QNLP Student Feedback Analyser...
echo ===========================================

start "QNLP Backend" cmd /k "cd server && python -m uvicorn main:app --reload"
echo Backend started...

start "QNLP Frontend" cmd /k "cd client && npm run dev"
echo Frontend started...

echo ===========================================
echo Project is running!
echo Frontend: http://localhost:5173
echo Backend: http://127.0.0.1:8000
pause
