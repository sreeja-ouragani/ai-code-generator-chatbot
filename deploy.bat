@echo off
echo ============================================
echo   AI Code Generator - GitHub Deployment
echo ============================================
echo.

echo Step 1: Initializing Git...
git init
echo.

echo Step 2: Adding all files...
git add .
echo.

echo Step 3: Creating initial commit...
git commit -m "Initial commit: AI Code Generator Chatbot"
echo.

echo ============================================
echo   Git repository initialized!
echo ============================================
echo.
echo Next steps:
echo 1. Create a new repository on GitHub
echo 2. Run these commands:
echo.
echo    git remote add origin https://github.com/YOUR_USERNAME/ai-code-generator-chatbot.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo 3. Then deploy to Vercel at https://vercel.com
echo.
echo See DEPLOYMENT_GUIDE.md for detailed instructions!
echo.
pause
