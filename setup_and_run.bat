@echo off
echo.
echo ==========================================
echo   🎬 Movie Sentiment Analyzer - Quick Setup
echo ==========================================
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

REM Remove old virtual environment if it exists
if exist ".venv" (
    echo 🔄 Removing old virtual environment...
    rmdir /s /q ".venv"
)

echo 📦 Creating fresh virtual environment...
python -m venv .venv --upgrade-deps
if errorlevel 1 (
    echo ⚠️  --upgrade-deps not supported, creating without it...
    python -m venv .venv
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        pause
        exit /b 1
    )
)

echo ✅ Virtual environment created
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

echo 📥 Installing dependencies...
echo   This may take a few minutes for first-time setup...
python -m pip install --upgrade pip >nul 2>&1
python -m pip install torch>=2.0.0 transformers>=4.44.0 gradio>=4.44.0 numpy>=1.24.0 scikit-learn>=1.3.0
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

echo ✅ Dependencies installed successfully!
echo.

echo 🚀 Starting Movie Sentiment Analyzer...
echo 🌐 Browser will open automatically at http://127.0.0.1:7860
echo 📝 Press Ctrl+C to stop the server
echo.

python -m src.app

echo.
echo 👋 Thanks for using Movie Sentiment Analyzer!
pause