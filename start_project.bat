
@echo off
title MediPredict Startup

cd /d "%~dp0"

echo ====================================
echo       MEDIPREDICT PROJECT
echo ====================================

echo Starting Backend...
start "MediPredict Backend" cmd /k ""%~dp0venv\Scripts\python.exe" -m uvicorn backend.main:app --host 127.0.0.1 --port 8000"

echo Starting Frontend...
start "MediPredict Frontend" cmd /k "cd /d "%~dp0frontend" && npm run build && npm run preview -- --host 127.0.0.1"

echo.
echo MediPredict startup commands launched.
echo Backend: http://127.0.0.1:8000
echo Frontend: http://localhost:4173
echo API Docs: http://127.0.0.1:8000/docs
echo.
pause
