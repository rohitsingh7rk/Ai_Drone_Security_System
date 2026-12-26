@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    where python >nul 2>&1
    if errorlevel 1 (
        echo Python not found. Install Python 3.11 or 3.12 with Add Python to PATH.
        exit /b 1
    )
    python -m venv .venv
    if errorlevel 1 exit /b 1
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo Dependency installation failed. Check internet access and Python version.
    exit /b 1
)
if not exist ".env" copy ".env.example" ".env" >nul
echo Setup complete. Run START_DRONE.bat next.
