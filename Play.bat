@echo off
cd /d "%~dp0"
setlocal
set "PYTHONPATH=%CD%\.deps"
python -c "import pygame" >nul 2>&1
if errorlevel 1 (
    python -m pip install --only-binary=:all: --target .deps -r requirements.txt
    if errorlevel 1 goto failed
)
python main.py
if errorlevel 1 goto failed
exit /b 0
:failed
echo Check your Python installation and internet connection.
pause
exit /b 1
