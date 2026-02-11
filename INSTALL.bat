@echo off
title NOXA - Quick Installer
color 0A

echo.
echo ========================================
echo    NOXA - Quick Installation Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH!
    echo.
    echo Please install Python 3.8+ from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b 1
)

echo [OK] Python is installed
python --version
echo.

REM Check if pip is available
pip --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] pip is not available!
    echo.
    pause
    exit /b 1
)

echo [OK] pip is available
echo.

REM Navigate to source directory
cd source

echo ========================================
echo Installing Dependencies...
echo ========================================
echo.

REM Install requirements
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo [ERROR] Failed to install dependencies!
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo To run NOXA:
echo   1. cd source
echo   2. python main.py
echo.
echo Optional: Install development tools
echo   pip install -r requirements-dev.txt
echo.
echo Optional: Run security scan
echo   bandit -r . -ll
echo   safety check
echo.

pause
