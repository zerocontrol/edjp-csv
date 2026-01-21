@echo off
setlocal

REM Go to script directory
cd /d "%~dp0"

REM Create virtual environment if it doesn't exist
if not exist ".venv\" (
    echo Creating virtual environment...
    py -m venv .venv
)

REM Upgrade pip and install requirements
echo Installing requirements...
call .venv\Scripts\python.exe -m pip install --upgrade pip >nul
call .venv\Scripts\python.exe -m pip install -r requirements.txt

REM Run the script
echo Running EDJP clipboard exporter...
call .venv\Scripts\python.exe edjp_clipboard_to_csv.py

echo.
echo Done.
pause
