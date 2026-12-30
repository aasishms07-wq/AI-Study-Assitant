@echo off
cd /d "%~dp0"
set "PYTHON_CMD=python"
where python >nul 2>nul
if not errorlevel 1 goto setup
if exist "%USERPROFILE%\anaconda3\python.exe" goto anaconda
where py >nul 2>nul
if not errorlevel 1 (
    set "PYTHON_CMD=py"
    goto setup
)
echo Python was not found. Install Python or open Anaconda Prompt.
pause
exit /b 1
:anaconda
set "PYTHON_CMD=%USERPROFILE%\anaconda3\python.exe"
:setup
if exist ".venv\Scripts\python.exe" goto install
"%PYTHON_CMD%" -m venv .venv
if errorlevel 1 goto failed
:install
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
".venv\Scripts\python.exe" -m streamlit run app.py
if errorlevel 1 goto failed
exit /b 0
:failed
echo Setup or app failed. Please copy the error shown above.
pause
exit /b 1
