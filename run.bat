@echo off
REM Online Quiz System - O Level Project
REM Student: Aakriti | Registration: 167855
REM Course: O Level | Session: 2025-26

echo.
echo ============================================
echo   ONLINE QUIZ SYSTEM - STARTING
echo   Student: Aakriti
echo   Registration: 167855
echo ============================================
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python not found
    pause
    exit /b 1
)

REM Install packages
echo Installing packages...
pip install -r requirements.txt >nul 2>&1

REM Start application
echo.
echo Starting Flask server...
echo.
cd app
set PORT=5000
python app.py
pause

pip install -r requirements.txt

REM Generate documentation
echo.
echo Generating PDF documentation...
python generate_documentation.py

REM Run the Flask app
echo.
echo ============================================
echo   STARTING FLASK SERVER
echo ============================================
echo.
echo The application will be available at:
echo   http://localhost:5000
echo.
echo Demo Credentials:
echo   Username: student1
echo   Password: password123
echo.
echo Press Ctrl+C to stop the server
echo ============================================
echo.

cd app
python app.py

pause
