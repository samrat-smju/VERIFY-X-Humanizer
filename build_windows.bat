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
".venv\Scripts\python.exe" -m PyInstaller --noconfirm --clean --onedir --windowed --name VERIFYX --add-data "app/static;app/static" --collect-all webview --collect-all uvicorn --hidden-import app.main desktop.py
if errorlevel 1 goto :error
echo Build complete: dist\VERIFYX\VERIFYX.exe
echo This is an unsigned development build. Test it on a clean Windows machine.
pause
goto :eof
:error
echo Build failed. Review the error output above.
pause
exit /b 1
