#!/bin/bash
# Dependency Installation Script with ChromaDB macOS Fix
# This script handles the chromadb build issue on macOS

set -e

echo "🔧 Installing dependencies with macOS compatibility fixes..."

# Activate virtual environment if not already activated
if [ -z "$VIRTUAL_ENV" ]; then
    if [ -d "venv" ]; then
        echo "✅ Activating existing virtual environment..."
        source venv/bin/activate
    else
        echo "❌ Virtual environment not found. Please create it first:"
        echo "   python3 -m venv venv"
        exit 1
    fi
fi

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip setuptools wheel

# Install build tools
echo "📦 Installing build dependencies..."
pip install cmake pybind11

# Install numpy first (chromadb dependency, has pre-built wheels)
echo "📥 Installing numpy..."
pip install "numpy<2.0.0"

# Set compiler flags for macOS (fixes -march=native issue)
export CFLAGS="-O2"
export CXXFLAGS="-O2"
export MACOSX_DEPLOYMENT_TARGET=10.14

# For Apple Silicon (M1/M2), also set these
if [[ $(uname -m) == "arm64" ]]; then
    export ARCHFLAGS="-arch arm64"
fi

# Install chromadb - try multiple methods
echo "📥 Installing chromadb (this may take 3-5 minutes)..."

# Method 1: Try with pre-built wheel (fastest, if available)
pip install chromadb --only-binary :all: 2>/dev/null && {
    echo "✅ ChromaDB installed from pre-built wheel"
} || {
    # Method 2: Try normal install (may use wheel if available)
    echo "⚠️  Pre-built wheel not available, trying standard install..."
    pip install chromadb 2>&1 | tee /tmp/chromadb_install.log || {
        # Method 3: Try with build isolation disabled
        echo "⚠️  Standard install failed, trying with custom build flags..."
        pip install chromadb --no-build-isolation || {
            # Method 4: Try patching and installing from source
            echo "⚠️  Trying to patch build process..."
            if [ -f "patch_chromadb.py" ]; then
                python3 patch_chromadb.py
            fi
            pip install chromadb --no-cache-dir || {
                echo "❌ ChromaDB installation failed after multiple attempts."
                echo ""
                echo "💡 Troubleshooting options:"
                echo "   1. Update Xcode Command Line Tools: xcode-select --install"
                echo "   2. Install cmake: brew install cmake"
                echo "   3. Try installing manually: pip install chromadb --verbose"
                echo "   4. Check error log: cat /tmp/chromadb_install.log"
                exit 1
            }
        }
    }
}

# Install remaining dependencies
echo "📥 Installing remaining dependencies from requirements.txt..."
pip install fastapi uvicorn pydantic-settings python-dotenv requests beautifulsoup4 lxml youtube-transcript-api sentence-transformers groq validators

echo ""
echo "✅ All dependencies installed successfully!"
echo ""
