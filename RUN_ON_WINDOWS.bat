@echo off
REM Run this after the initial setup steps in README.md
cd /d "%~dp0"
.venv\Scripts\python.exe -m streamlit run app.py
pause
