#!/bin/bash

# API Key Scanner - Quick Start Script
# This script makes it easy to run the scanner

echo "🔐 API Key and Password Scanner"
echo "================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    echo ""
    echo "Please install Python 3 first:"
    echo "  Ubuntu/Debian: sudo apt install python3 python3-pip"
    echo "  macOS: brew install python"
    echo "  Windows: Download from https://www.python.org/downloads/"
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Run the scanner
python3 scanner.py

echo ""
echo "For more information, see README.md"
