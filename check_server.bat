@echo off
echo ========================================
echo Employee API - Server Status Check
echo ========================================
echo.

echo Checking if server is running on port 5000...
echo.

netstat -an | findstr :5000

if %ERRORLEVEL% EQU 0 (
    echo.
    echo [OK] Server is running on port 5000
    echo.
    echo Testing API connection...
    echo.
    curl http://localhost:5000
    echo.
    echo.
    echo ========================================
    echo Your IP Addresses:
    echo ========================================
    ipconfig | findstr /i "IPv4"
    echo.
    echo Use one of these IP addresses to connect from production server
    echo Example: http://YOUR_IP:5000/api/employees
    echo.
) else (
    echo.
    echo [ERROR] Server is NOT running on port 5000
    echo.
    echo Please start the server first:
    echo 1. Double-click install_and_run.bat
    echo    OR
    echo 2. Run: python employee_api.py
    echo.
)

echo ========================================
pause

@REM Made with Bob
