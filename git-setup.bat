@echo off
echo Initializing Git Repository...
cd /d "%~dp0"

git init
echo.

echo Adding all files...
git add .
echo.

echo Creating initial commit...
git commit -m "Initial commit: AI Chatbot with Flask and OpenAI integration"
echo.

echo Creating main branch...
git branch -M main
echo.

echo ========================================
echo Git repository initialized successfully!
echo ========================================
echo.
echo Next steps:
echo 1. Create a new repository on GitHub
echo 2. Run: git remote add origin https://github.com/yourusername/python-chatbot.git
echo 3. Run: git push -u origin main
echo.
pause
