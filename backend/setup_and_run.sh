#!/bin/bash
# Setup and Run Script for Fact Checker Backend
# Requires Python 3.11+

set -e

echo "🔧 Setting up Fact Checker Backend with Python 3.12+..."

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "📌 Python version: $PYTHON_VERSION"

# Check if Python 3.11+
REQUIRED_VERSION="3.11"
if ! python3 -c "import sys; exit(0 if sys.version_info >= (3, 11) else 1)"; then
    echo "❌ Error: Python 3.11+ is required. Found: $PYTHON_VERSION"
    exit 1
fi

# Navigate to backend directory
cd "$(dirname "$0")"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

# Use the dedicated installation script
if [ -f "install_dependencies.sh" ]; then
    echo "📦 Running dependency installation script..."
    chmod +x install_dependencies.sh
    ./install_dependencies.sh
else
    echo "📥 Installing dependencies (fallback method)..."
    pip install --upgrade pip setuptools wheel
    pip install -r requirements.txt
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found. Creating template..."
    cat > .env << EOF
# Groq API Configuration
GROQ_API_KEY=your_groq_api_key_here

# Optional: Override defaults
# DEBUG=True
# MAX_URLS=10
# GROQ_MODEL=llama-3.1-8b-instant
EOF
    echo "📝 Please edit .env file and add your GROQ_API_KEY"
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "🚀 Starting FastAPI server..."
echo "   Access API docs at: http://localhost:5000/docs"
echo "   API endpoint: http://localhost:5000/api"
echo ""

# Run the FastAPI server
python main.py
