@echo off
chcp 65001 >nul
title Spam Detection - Auto Launcher
cd /d "%~dp0"

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                                                              ║
echo ║     🛡️  SPAM MAIL DETECTION SYSTEM - AUTO LAUNCHER          ║
echo ║                                                              ║
echo ║     Group: Medi Triage  ^|  Developer: Akbar Ali            ║
echo ║     LinkedIn: AksaNexus7                                     ║
echo ║                                                             ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

:: Check if virtual environment exists
if not exist "spam_env\Scripts\python.exe" (
    echo ❌ Virtual environment not found! Creating now...
    python -m venv spam_env
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment.
        echo    Make sure Python is installed and in PATH.
        pause
        exit /b 1
    )
    echo ✅ Virtual environment created.
    echo 📦 Installing dependencies...
    spam_env\Scripts\python.exe -m pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install dependencies.
        pause
        exit /b 1
    )
    echo ✅ Dependencies installed.
) else (
    echo ✅ Virtual environment found.
)

echo.
echo 🚀 Launching Spam Detection System...
echo.

:: Launch the master launcher
spam_env\Scripts\python.exe run.py

:: Pause if script exits unexpectedly
if errorlevel 1 (
    echo.
    echo ❌ An error occurred.
    pause
)

