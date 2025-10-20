@echo off
setlocal enabledelayedexpansion
title Web Email Validator - Launcher
color 0A
cls

echo.
echo    ===================================================
echo    WEB EMAIL VALIDATOR - ONE CLICK LAUNCHER
echo    ===================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    color 0C
    echo    ERROR: Python not found!
    echo.
    echo    Install from: https://www.python.org/downloads/
    echo    CHECK: "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

echo    [OK] Python installed
echo.

REM Install dependencies
echo    Installing dependencies...
echo.
pip install -q Flask==3.0.3 dnspython==2.5.0 Flask-Cors==4.0.1

if errorlevel 1 (
    color 0C
    echo    ERROR during installation!
    echo.
    echo    Trying alternative method...
    echo.
    pip install Flask dnspython Flask-Cors
    if errorlevel 1 (
        echo    Installation failed. Check internet connection.
        pause
        exit /b 1
    )
)

color 0A
echo    [OK] Dependencies installed
echo.
echo    ===================================================
echo    STARTING SERVER...
echo    ===================================================
echo.
echo    Open browser: http://localhost:5000
echo    Press Ctrl+C to stop
echo.
timeout /t 2 /nobreak >nul

REM Open browser
start http://localhost:5000

REM Run app
python app.py
