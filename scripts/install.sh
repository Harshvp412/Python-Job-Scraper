#!/bin/bash

# Python Job Scraper Installation Script
# This script sets up the complete environment for the job scraper

set -e  # Exit on any error

echo "🚀 Python Job Scraper Installation Script"
echo "========================================"

# Check Python version
echo "📋 Checking Python version..."
python_version=$(python3 --version 2>&1 | grep -oP '\d+\.\d+' | head -1)
required_version="3.10"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Python $required_version+ is required. Found: $python_version"
    exit 1
fi

echo "✅ Python version: $python_version"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "🔧 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "🔧 Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Install Playwright browsers
echo "🌐 Installing Playwright browsers..."
playwright install chromium

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p logs
mkdir -p data

# Copy environment file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "⚙️  Creating environment configuration..."
    cp env.example .env
    echo "✅ Environment file created. Please edit .env with your settings."
else
    echo "✅ Environment file already exists"
fi

# Check MongoDB
echo "🗄️  Checking MongoDB..."
if command -v mongod &> /dev/null; then
    echo "✅ MongoDB is installed"
    
    # Check if MongoDB is running
    if pgrep -x "mongod" > /dev/null; then
        echo "✅ MongoDB is running"
    else
        echo "⚠️  MongoDB is not running. Please start it with: mongod --dbpath /path/to/data"
    fi
else
    echo "⚠️  MongoDB is not installed. Please install MongoDB 6.0+"
    echo "   Ubuntu/Debian: sudo apt-get install mongodb"
    echo "   macOS: brew install mongodb/brew/mongodb-community"
    echo "   Or use Docker: docker run -d --name mongodb -p 27017:27017 mongo:6.0"
fi

# Test installation
echo "🧪 Testing installation..."
python -c "import job_scraper; print('✅ Job scraper package imported successfully')"

echo ""
echo "🎉 Installation completed successfully!"
echo ""
echo "📖 Next steps:"
echo "1. Edit .env file with your configuration"
echo "2. Start MongoDB if not running"
echo "3. Initialize database: python -m job_scraper.cli init"
echo "4. Validate scrapers: python -m job_scraper.cli validate"
echo "5. Start scraping: python -m job_scraper.cli scrape-dynamic --source all --max-jobs 100"
echo "6. Start API server: python -m job_scraper.cli serve"
echo ""
echo "📚 For more information, see README.md"
echo "🐳 For Docker deployment, see docker-compose.yml"
