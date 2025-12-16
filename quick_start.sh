#!/bin/bash
# Quick Start Script for RAG Assessment
# Run this for automated setup

echo "🚀 RAG Assessment Templates - Quick Start"
echo "=========================================="

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $python_version"

# Check if uv is installed
if command -v uv &> /dev/null; then
    echo "✓ uv is installed (using fast package manager)"
    USE_UV=true
else
    echo "⚠️  uv not found, using pip (slower)"
    echo "   Install uv for 10-100x faster installs: https://astral.sh/uv"
    USE_UV=false
fi

# Create virtual environment (optional but recommended)
read -p "Create virtual environment? (y/n): " create_venv
if [ "$create_venv" = "y" ]; then
    echo "📦 Creating virtual environment..."
    if [ "$USE_UV" = true ]; then
        uv venv
    else
        python3 -m venv venv
    fi
    source venv/bin/activate 2>/dev/null || source .venv/bin/activate
    echo "✓ Virtual environment activated"
fi

# Install dependencies
echo ""
echo "📦 Installing dependencies..."
if [ "$USE_UV" = true ]; then
    uv pip install -r requirements.txt
else
    pip install -r requirements.txt --quiet
fi
echo "✓ Dependencies installed"

# Setup .env file
if [ ! -f .env ]; then
    echo ""
    echo "🔑 Setting up .env file..."
    cp .env.template .env
    echo "✓ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file and add your API keys!"
    echo "   At minimum, add your OPENAI_API_KEY"
else
    echo "✓ .env file already exists"
fi

# Run tests
echo ""
echo "🧪 Running setup tests..."
python3 test_setup.py

echo ""
echo "=========================================="
echo "🎉 Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your OPENAI_API_KEY"
echo "2. Run: python app.py"
echo "3. Open: http://localhost:7860"
echo ""
echo "For help, see README.md or CHEATSHEET.md"
echo "=========================================="
