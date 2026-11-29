@echo off
title Gym Management System - Version Upgrade Utility
setlocal
cd /d "%~dp0"

echo =====================================================================
echo   GYM MANAGEMENT SYSTEM - VERSION UPGRADE UTILITY
echo   HS Services Agency SaaS Desktop Application
echo =====================================================================
echo.

where python.exe >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    python.exe "%~dp0update_version.py" %*
    goto :done
)

where py.exe >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    py.exe "%~dp0update_version.py" %*
    goto :done
)

echo [ERROR] Python was not found in your system PATH!
echo Please install Python 3 or add it to PATH.
echo.

:done
echo.
pause
