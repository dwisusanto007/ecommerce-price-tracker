@echo off
REM E-Commerce Price Tracker - Installation Script for Windows

echo ============================================================
echo   E-COMMERCE PRICE TRACKER - INSTALLATION
echo ============================================================
echo.

REM Check Python
echo Checking Python version...
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found. Please install Python 3.8 or higher
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

python --version
echo Python found
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

if errorlevel 1 (
    echo Error: Failed to create virtual environment
    pause
    exit /b 1
)

echo Virtual environment created
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip >nul 2>&1

REM Install dependencies
echo Installing dependencies...
echo This may take a few minutes...
pip install -r requirements.txt

if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo Dependencies installed
echo.

REM Check for Chrome
echo Checking for Google Chrome...
if exist "C:\Program Files\Google\Chrome\Application\chrome.exe" (
    echo Chrome found
) else if exist "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe" (
    echo Chrome found
) else (
    echo Warning: Chrome not found. Please install Google Chrome:
    echo https://www.google.com/chrome/
)
echo.

REM Check for ChromeDriver
echo Checking for ChromeDriver...
where chromedriver >nul 2>&1
if errorlevel 1 (
    echo ChromeDriver not found
    echo.
    echo Installing ChromeDriver automatically...
    pip install webdriver-manager
    echo webdriver-manager installed (will auto-download ChromeDriver)
) else (
    echo ChromeDriver found
)
echo.

REM Create directories
echo Creating directories...
if not exist "output" mkdir output
if not exist "logs" mkdir logs
echo Directories created
echo.

REM Test installation
echo Testing installation...
python -c "import selenium; import pandas; import openpyxl; print('All imports successful')"

if errorlevel 1 (
    echo Error: Import test failed
    pause
    exit /b 1
)

echo.
echo ============================================================
echo   INSTALLATION COMPLETE!
echo ============================================================
echo.
echo Next steps:
echo.
echo 1. Activate virtual environment:
echo    venv\Scripts\activate
echo.
echo 2. Run the scraper:
echo    python main.py
echo.
echo 3. Check documentation:
echo    - README.md (full documentation)
echo    - QUICKSTART.md (quick start guide)
echo    - PORTFOLIO.md (portfolio tips)
echo.
echo Happy scraping!
echo.
pause
