@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Run setup.bat first to create the environment and install dependencies.
    pause
    exit /b 1
)
echo Starting local drone simulation dashboard...
echo Open http://127.0.0.1:8501 in your browser. Keep this terminal open.
".venv\Scripts\python.exe" -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
if errorlevel 1 (
    echo Startup failed. Check the error above and README.md.
    pause
    exit /b 1
)
