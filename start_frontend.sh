#!/bin/bash

echo "🎮 Gaming Performance Analytics & Strategy Optimizer"
echo "=================================================="
echo ""
echo "🌐 Starting frontend dashboard..."
echo ""

# Navigate to frontend directory
cd frontend

# Check if Python3 is available
if command -v python3 &> /dev/null; then
    PORT=${1:-8000}
    echo "📡 Frontend server running on http://localhost:$PORT"
    echo "Press Ctrl+C to stop"
    echo ""
    python3 -m http.server $PORT
else
    echo "⚠️ Python3 not found. Starting with Python..."
    PORT=${1:-8000}
    echo "📡 Frontend server running on http://localhost:$PORT"
    echo "Press Ctrl+C to stop"
    echo ""
    python -m http.server $PORT
fi
