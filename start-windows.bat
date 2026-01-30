@echo off
REM Python Chatbot Startup Script for Windows

echo ========================================
echo Python Chatbot - Startup Script
echo ========================================

REM Check if backend exists
if not exist "backend\" (
    echo Error: backend folder not found!
    pause
    exit /b 1
)

REM Change to backend directory
cd backend

REM Check if .env file exists
if not exist ".env" (
    echo.
    echo WARNING: .env file not found!
    echo Please create .env file in the backend folder with:
    echo OPENAI_API_KEY=your_api_key_here
    echo DOMAIN_TYPE=dental_clinic
    echo.
    pause
    exit /b 1
)

REM Check if venv exists
if not exist "venv\" (
    echo.
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created.
)

REM Activate virtual environment
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if requirements are installed
pip list | findstr Flask >nul
if errorlevel 1 (
    echo.
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Start the Flask application
echo.
echo ========================================
echo Starting Chatbot Backend...
echo ========================================
echo.
echo Backend running at: http://localhost:5000
echo Frontend: Open frontend/index.html in your browser
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
