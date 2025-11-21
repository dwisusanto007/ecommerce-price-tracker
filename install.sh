#!/bin/bash

# E-Commerce Price Tracker - Installation Script
# This script will set up the project and install all dependencies

echo "============================================================"
echo "  E-COMMERCE PRICE TRACKER - INSTALLATION"
echo "============================================================"
echo ""

# Check Python version
echo "🔍 Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "   Found Python $python_version"

# Check if Python 3.8+
required_version="3.8"
if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then 
    echo "❌ Error: Python 3.8 or higher is required"
    exit 1
fi

echo "✅ Python version OK"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "❌ Failed to create virtual environment"
    exit 1
fi

echo "✅ Virtual environment created"
echo ""

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1

# Install dependencies
echo "📥 Installing dependencies..."
echo "   This may take a few minutes..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed"
echo ""

# Check for Chrome
echo "🔍 Checking for Google Chrome..."
if command -v google-chrome &> /dev/null || command -v chromium-browser &> /dev/null; then
    echo "✅ Chrome found"
else
    echo "⚠️  Chrome not found. Please install Google Chrome:"
    echo "   https://www.google.com/chrome/"
fi
echo ""

# Check for ChromeDriver
echo "🔍 Checking for ChromeDriver..."
if command -v chromedriver &> /dev/null; then
    chromedriver_version=$(chromedriver --version 2>&1 | awk '{print $2}')
    echo "✅ ChromeDriver found (version $chromedriver_version)"
else
    echo "⚠️  ChromeDriver not found"
    echo ""
    echo "📥 Installing ChromeDriver automatically..."
    pip install webdriver-manager
    echo "✅ webdriver-manager installed (will auto-download ChromeDriver)"
fi
echo ""

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p output
mkdir -p logs
echo "✅ Directories created"
echo ""

# Test installation
echo "🧪 Testing installation..."
python3 -c "import selenium; import pandas; import openpyxl; print('✅ All imports successful')"

if [ $? -ne 0 ]; then
    echo "❌ Import test failed"
    exit 1
fi

echo ""
echo "============================================================"
echo "  ✅ INSTALLATION COMPLETE!"
echo "============================================================"
echo ""
echo "📝 Next steps:"
echo ""
echo "1. Activate virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Run the scraper:"
echo "   python main.py"
echo ""
echo "3. Check documentation:"
echo "   - README.md (full documentation)"
echo "   - QUICKSTART.md (quick start guide)"
echo "   - PORTFOLIO.md (portfolio tips)"
echo ""
echo "🎉 Happy scraping!"
echo ""
