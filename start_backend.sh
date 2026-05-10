#!/bin/bash

echo "🎮 Gaming Performance Analytics & Strategy Optimizer"
echo "=================================================="
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python3 found"

# Install dependencies if needed
echo ""
echo "📦 Checking dependencies..."
pip install -q -r requirements.txt

# Start backend
echo ""
echo "🚀 Starting backend API on http://localhost:5000"
echo "Press Ctrl+C to stop"
echo ""

cd backend
python app.py
