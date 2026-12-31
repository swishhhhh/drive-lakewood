@echo off
setlocal EnableDelayedExpansion
cd /d "%~dp0"
set "URL=http://127.0.0.1:8000/Drive%%20Lakewood.html"

call :is_listening
if not errorlevel 1 goto open_page

echo Starting Drive Lakewood server...
start "Drive Lakewood Server" /MIN python start_server.py --no-browser

set /a tries=0
:wait_for_server
ping -n 2 127.0.0.1 >nul
call :is_listening
if not errorlevel 1 goto open_page
set /a tries+=1
if !tries! lss 15 goto wait_for_server

echo The server did not start on port 8000.
pause
exit /b 1

:open_page
start "" "%URL%"
exit /b 0

:is_listening
netstat -ano | findstr /C:":8000" | findstr /C:"LISTENING" >nul
exit /b %errorlevel%
