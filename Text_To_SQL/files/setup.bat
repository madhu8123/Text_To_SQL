@echo off
echo ========================================
echo Text-to-SQL Generator - Setup Script
echo ========================================
echo.

REM Check Python
echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)
echo.

REM Ask about virtual environment
set /p VENV="Do you want to create a virtual environment? (y/n): "

if /i "%VENV%"=="y" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created
    echo.
    
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
    echo Virtual environment activated
    echo.
)

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt
echo Dependencies installed
echo.

echo ========================================
echo Setup completed successfully!
echo.
echo To run the application:
echo.
echo   Basic version:
echo     streamlit run app.py
echo.
echo   Advanced version:
echo     streamlit run app_advanced.py
echo.

if /i "%VENV%"=="y" (
    echo Note: Make sure to activate the virtual environment first:
    echo     venv\Scripts\activate.bat
    echo.
)

echo ========================================
pause
