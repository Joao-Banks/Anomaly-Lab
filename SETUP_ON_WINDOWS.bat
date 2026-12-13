@echo off
REM Requires Python installed and available as py
cd /d "%~dp0"
py -m venv .venv
if errorlevel 1 ( echo Failed to create the environment & pause & exit /b 1 )
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 ( echo Package installation failed & pause & exit /b 1 )
.venv\Scripts\python.exe -m pytest -q
pause
