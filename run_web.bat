@echo off
cd /d "%~dp0web"
start "" http://127.0.0.1:8766
py -3 -m http.server 8766 --bind 127.0.0.1
if errorlevel 1 python -m http.server 8766 --bind 127.0.0.1
pause
