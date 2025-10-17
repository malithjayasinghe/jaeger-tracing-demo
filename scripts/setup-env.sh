#!/bin/bash
# Setup Python environment and install dependencies

set -e

echo "🔧 Setting up Jaeger Telemetry Project Environment..."
echo "==================================================="

# Check Python version
python_version=$(python3 --version 2>&1)
echo "🐍 Using: $python_version"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "⚡ Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "📈 Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📚 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Environment setup complete!"
echo ""  
echo "🎯 Next steps:"
echo "1. Activate the environment: source venv/bin/activate"
echo "2. Start Jaeger: ./scripts/start-jaeger.sh"
echo "3. Run examples: python examples/ecommerce_app.py"
echo ""
echo "Happy coding! 🚀"