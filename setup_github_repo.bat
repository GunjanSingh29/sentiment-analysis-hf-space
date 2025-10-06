@echo off
echo 🚀 GitHub Repository Setup Script
echo ================================

echo.
echo This script will help you connect your local repository to GitHub.
echo.
echo First, make sure you have:
echo 1. Created a new repository on GitHub.com
echo 2. NOT initialized it with README, .gitignore, or license
echo.

set /p GITHUB_USERNAME="Enter your GitHub username: "
set /p REPO_NAME="Enter your repository name (e.g., sentiment-analysis-hf-space): "

echo.
echo 📋 Commands to run:
echo ===================
echo git remote add origin https://github.com/%GITHUB_USERNAME%/%REPO_NAME%.git
echo git branch -M main
echo git push -u origin main
echo.

set /p CONFIRM="Do you want to run these commands now? (y/n): "

if /i "%CONFIRM%"=="y" (
    echo.
    echo 🔗 Adding remote origin...
    git remote add origin https://github.com/%GITHUB_USERNAME%/%REPO_NAME%.git
    
    echo.
    echo 🌿 Setting main branch...
    git branch -M main
    
    echo.
    echo 📤 Pushing to GitHub...
    git push -u origin main
    
    echo.
    echo ✅ Success! Your repository is now on GitHub:
    echo https://github.com/%GITHUB_USERNAME%/%REPO_NAME%
    echo.
    echo 🎉 Next steps:
    echo 1. Visit your repository on GitHub
    echo 2. Deploy to Hugging Face Spaces using the deployment guide
    echo 3. Share your model with the community!
) else (
    echo.
    echo 📋 Manual setup:
    echo Run these commands in your terminal:
    echo git remote add origin https://github.com/%GITHUB_USERNAME%/%REPO_NAME%.git
    echo git branch -M main
    echo git push -u origin main
)

echo.
pause
