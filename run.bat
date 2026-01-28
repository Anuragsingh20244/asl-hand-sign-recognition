@echo off
echo ========================================
echo ASL Hand Sign Recognition System
echo ========================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b
)

echo.
echo Python found! Checking if dependencies are installed...
echo.

pip show opencv-python >nul 2>&1
if errorlevel 1 (
    echo Installing required packages...
    echo This may take 5-10 minutes...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo.
        echo ERROR: Failed to install dependencies!
        echo Try running: python -m pip install --upgrade pip
        echo Then run this script again
        pause
        exit /b
    )
) else (
    echo Dependencies already installed!
)

echo.
echo ========================================
echo Starting ASL Hand Sign Recognition...
echo ========================================
echo.

python main.py

if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start!
    echo Check the error messages above
    pause
)
