@echo off
REM Forest Ecosystem Monitor - dev launcher (Windows)
REM Opens two windows: backend (uvicorn :8000) and frontend (next :3001)

cd /d "%~dp0backend"
start "Backend API :8000" cmd /k "set DATABASE_URL=sqlite+aiosqlite:///./dev.db && venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000"

cd /d "%~dp0frontend"
start "Frontend :3001" cmd /k "npm run dev -- -p 3001"

echo.
echo Backend  : http://localhost:8000/docs
echo Frontend : http://localhost:3001
echo Login    : admin / AdminPass123!
echo.
