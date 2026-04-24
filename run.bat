@echo off
echo.
echo =====================================
echo   🎬 Movie Sentiment Analyzer Setup
echo =====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Create virtual environment if it doesn't exist or if it's broken
if not exist ".venv" (
    echo 📦 Creating virtual environment...
    python -m venv .venv --upgrade-deps
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        echo Trying without --upgrade-deps...
        python -m venv .venv
        if errorlevel 1 (
            echo ❌ Failed to create virtual environment
            pause
            exit /b 1
        )
    )
    echo ✅ Virtual environment created
) else (
    echo ✅ Virtual environment already exists
    REM Check if pip exists in venv, if not recreate
    if not exist ".venv\Scripts\pip.exe" (
        echo 🔄 Virtual environment is broken, recreating...
        rmdir /s /q ".venv"
        python -m venv .venv --upgrade-deps
        if errorlevel 1 (
            echo ❌ Failed to recreate virtual environment with --upgrade-deps
            echo Trying without --upgrade-deps...
            python -m venv .venv
            if errorlevel 1 (
                echo ❌ Failed to recreate virtual environment
                pause
                exit /b 1
            )
        )
        echo ✅ Virtual environment recreated
    )
)

echo.
echo 🔧 Activating virtual environment...
call .venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Failed to activate virtual environment
    pause
    exit /b 1
)

echo ✅ Virtual environment activated
echo.

echo 📥 Installing/updating dependencies...
echo   • Installing requirements (this may take a few minutes)...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

echo ✅ Dependencies installed
echo.

echo 🚀 Starting Movie Sentiment Analyzer...
echo 🌐 Browser will open automatically at http://127.0.0.1:7860
echo 📝 Press Ctrl+C to stop the server
echo.

python -m src.app

echo.
echo 👋 Thanks for using Movie Sentiment Analyzer!
pause