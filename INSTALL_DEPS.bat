@echo off
REM Manual installation script
echo Installing Python packages...
echo.

pip install Flask==3.0.3
if errorlevel 1 goto error

pip install dnspython==2.5.0
if errorlevel 1 goto error

pip install Flask-Cors==4.0.1
if errorlevel 1 goto error

echo.
echo All dependencies installed successfully!
echo.
echo Now run: python app.py
echo.
pause
exit /b 0

:error
echo.
echo ERROR: Installation failed!
echo.
echo Try upgrading pip first:
echo   python -m pip install --upgrade pip
echo.
pause
exit /b 1
