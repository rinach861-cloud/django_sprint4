@echo off
cd /d "%~dp0"
if exist "runtime\python.exe" (
  "runtime\python.exe" -B start.py
) else (
  if not exist ".venv\Scripts\python.exe" (
    python -m venv .venv || goto fail
  )
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt || goto fail
  ".venv\Scripts\python.exe" start.py
)
if not errorlevel 1 exit /b 0
:fail
echo Startup failed. Extract the entire portable ZIP to a writable folder.
pause
exit /b 1
