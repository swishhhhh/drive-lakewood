@echo off
setlocal EnableDelayedExpansion
cd /d "%~dp0"

call :kill_port 8000
call :kill_port 8001
echo.
echo Drive Lakewood servers on ports 8000 and 8001 are stopped.
exit /b 0

:kill_port
set "PORT=%~1"
set "FOUND="
set "LAST="
for /f "tokens=5" %%P in ('netstat -ano ^| findstr /C:":%PORT%" ^| findstr /C:"LISTENING"') do (
  if not "%%P"=="0" if not "%%P"=="!LAST!" (
    echo Stopping PID %%P on port %PORT%...
    taskkill /F /PID %%P >nul 2>&1
    set "LAST=%%P"
    set "FOUND=1"
  )
)
if not defined FOUND echo Nothing was listening on port %PORT%.
goto :eof
