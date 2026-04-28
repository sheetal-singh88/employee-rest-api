@echo off
echo ========================================
echo Publish Employee REST API to GitHub
echo ========================================
echo.

REM Check if Git is installed
where git >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Git is not installed!
    echo.
    echo Please install Git first:
    echo 1. Go to https://git-scm.com/download/win
    echo 2. Download and install Git
    echo 3. Restart this script
    echo.
    pause
    exit /b 1
)

echo [OK] Git is installed
git --version
echo.

REM Check if already initialized
if exist ".git" (
    echo [INFO] Git repository already initialized
    echo.
) else (
    echo Initializing Git repository...
    git init
    echo.
)

echo Adding files to Git...
git add .
echo.

echo Creating commit...
set /p commit_message="Enter commit message (or press Enter for default): "
if "%commit_message%"=="" set commit_message=Initial commit: Employee REST API

git commit -m "%commit_message%"
echo.

echo ========================================
echo Next Steps:
echo ========================================
echo.
echo 1. Create a new repository on GitHub:
echo    - Go to https://github.com/new
echo    - Name: employee-rest-api
echo    - Description: REST API for Employee Management
echo    - Visibility: Public
echo    - DO NOT initialize with README
echo.
echo 2. Copy your repository URL (it will look like):
echo    https://github.com/YOUR_USERNAME/employee-rest-api.git
echo.
echo 3. Run these commands (replace YOUR_USERNAME):
echo.
echo    git remote add origin https://github.com/YOUR_USERNAME/employee-rest-api.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo ========================================
echo.
echo Would you like to add the remote now? (y/n)
set /p add_remote=

if /i "%add_remote%"=="y" (
    echo.
    set /p repo_url="Enter your GitHub repository URL: "
    git remote add origin !repo_url!
    echo.
    echo Remote added successfully!
    echo.
    echo Now pushing to GitHub...
    git branch -M main
    git push -u origin main
    echo.
    echo ========================================
    echo [SUCCESS] Published to GitHub!
    echo ========================================
    echo.
    echo Your repository is now live at:
    echo !repo_url!
    echo.
) else (
    echo.
    echo Repository prepared for GitHub.
    echo Run the commands above when ready to push.
    echo.
)

echo See GITHUB_SETUP.md for detailed instructions.
echo.
pause

@REM Made with Bob
