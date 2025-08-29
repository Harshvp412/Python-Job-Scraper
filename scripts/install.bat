@echo off
REM Python Job Scraper Installation Script for Windows
REM This script sets up the complete environment for the job scraper

echo 🚀 Python Job Scraper Installation Script
echo ========================================

REM Check Python version
echo 📋 Checking Python version...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.10+ from https://python.org
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set python_version=%%i
echo ✅ Python version: %python_version%

REM Check if virtual environment exists
if not exist "venv" (
    echo 🔧 Creating virtual environment...
    python -m venv venv
    echo ✅ Virtual environment created
) else (
    echo ✅ Virtual environment already exists
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo 🔧 Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo 📦 Installing Python dependencies...
pip install -r requirements.txt

REM Install Playwright browsers
echo 🌐 Installing Playwright browsers...
playwright install chromium

REM Create necessary directories
echo 📁 Creating directories...
if not exist "logs" mkdir logs
if not exist "data" mkdir data

REM Copy environment file if it doesn't exist
if not exist ".env" (
    echo ⚙️  Creating environment configuration...
    copy env.example .env
    echo ✅ Environment file created. Please edit .env with your settings.
) else (
    echo ✅ Environment file already exists
)

REM Check MongoDB
echo 🗄️  Checking MongoDB...
mongod --version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  MongoDB is not installed. Please install MongoDB 6.0+
    echo Download from: https://www.mongodb.com/try/download/community
    echo Or use Docker: docker run -d --name mongodb -p 27017:27017 mongo:6.0
) else (
    echo ✅ MongoDB is installed
    
    REM Check if MongoDB is running
    tasklist /FI "IMAGENAME eq mongod.exe" 2>NUL | find /I /N "mongod.exe">NUL
    if "%ERRORLEVEL%"=="0" (
        echo ✅ MongoDB is running
    ) else (
        echo ⚠️  MongoDB is not running. Please start it with: mongod --dbpath C:\path\to\data
    )
)

REM Test installation
echo 🧪 Testing installation...
python -c "import job_scraper; print('✅ Job scraper package imported successfully')"

echo.
echo 🎉 Installation completed successfully!
echo.
echo 📖 Next steps:
echo 1. Edit .env file with your configuration
echo 2. Start MongoDB if not running
echo 3. Initialize database: python -m job_scraper.cli init
echo 4. Validate scrapers: python -m job_scraper.cli validate
echo 5. Start scraping: python -m job_scraper.cli scrape-dynamic --source all --max-jobs 100
echo 6. Start API server: python -m job_scraper.cli serve
echo.
echo 📚 For more information, see README.md
echo 🐳 For Docker deployment, see docker-compose.yml
echo.
pause
