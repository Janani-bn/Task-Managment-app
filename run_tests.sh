#!/bin/bash

echo "🧪 Running Task Manager API Tests..."
echo ""

# Activate virtual environment
source venv/bin/activate

# Run pytest
pytest tests/test_api.py -v

echo ""
echo "✅ Tests completed!"
