@echo off
echo ========================================
echo Employee REST API - Python Version
echo Installation and Setup
echo ========================================
echo.

REM Check if Python is installed
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo.
    echo Please ensure Python is installed and added to PATH.
    pause
    exit /b 1
)

echo [OK] Python is installed
python --version
echo.

echo Installing Flask...
echo.

python -m pip install -r requirements.txt

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo [SUCCESS] Installation completed!
    echo ========================================
    echo.
    echo Starting the server...
    echo.
    echo The API will be available at:
    echo   http://localhost:5000
    echo.
    echo Press Ctrl+C to stop the server
    echo ========================================
    echo.
    
    python employee_api.py
) else (
    echo.
    echo ========================================
    echo [ERROR] Installation failed!
    echo ========================================
    echo.
    echo Please check the error messages above.
    echo.
    pause
)

@REM Made with Bob
