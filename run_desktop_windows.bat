@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  py -3 -m venv .venv
  if errorlevel 1 goto :error
)
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto :error
".venv\Scripts\python.exe" -m pip install -r requirements-desktop.txt
if errorlevel 1 goto :error
".venv\Scripts\python.exe" desktop.py
if errorlevel 1 goto :error
goto :eof
:error
echo Desktop setup or launch failed. Confirm Python 3.11+ is installed.
pause
exit /b 1
