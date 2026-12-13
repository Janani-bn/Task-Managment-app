#!/bin/bash

echo "🚀 Starting Task Manager Backend Server..."
echo ""

# Activate virtual environment
source venv/bin/activate

# Check if database exists, if not create it
if [ ! -f "database/tasks.db" ]; then
    echo "📦 Initializing database..."
    python3 backend/database.py
fi

# Start Flask server
echo "✅ Starting Flask server on http://localhost:5000"
echo "📱 Open frontend/index.html in your browser to use the app"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

cd backend && python3 app.py
