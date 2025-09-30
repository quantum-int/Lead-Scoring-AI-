#!/bin/bash
# Deploy script for Lead Scoring AI

echo "🚀 Deploying Lead Scoring AI System..."

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Install dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Initialize database
echo "🗄️ Initializing database..."
python init_db.py

# Start the API server
echo "🌐 Starting API server..."
echo "Access the dashboard at: https://ppl-ai-code-interpreter-files.s3.amazonaws.com/web/direct-files/55620166baeca30ab89bdb89e82ada13/386c005b-6928-4ea3-92b4-175a65f0b57d/index.html"
echo "API will be available at: http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"

python app.py
