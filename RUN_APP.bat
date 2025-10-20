@echo off
REM Web Email Validator - One Click Run Tool
REM This script installs dependencies and launches the app

echo.
echo ============================================
echo   WEB EMAIL VALIDATOR - ONE CLICK LAUNCHER
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found! 
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [1/4] Python found ✓
echo.

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pip not found!
    echo Please install pip or reinstall Python
    pause
    exit /b 1
)

echo [2/4] pip found ✓
echo.

REM Install/Update dependencies
echo [3/4] Installing dependencies...
echo This may take 1-2 minutes on first run...
echo.
pip install -q -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    echo Check your internet connection and try again
    pause
    exit /b 1
)
echo Dependencies installed ✓
echo.

REM Launch the Flask app
echo [4/4] Starting Web Email Validator...
echo.
echo ============================================
echo   APP RUNNING - OPENING BROWSER...
echo ============================================
echo.
echo App URL: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.
timeout /t 2 /nobreak >nul

REM Open browser
start http://localhost:5000

REM Run Flask app
python app.py
