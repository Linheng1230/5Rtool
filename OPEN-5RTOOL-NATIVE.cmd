@echo off
cd /d "%~dp0"
python native_preview_server.py
if errorlevel 1 pause
