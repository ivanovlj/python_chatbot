#!/bin/bash

# Python Chatbot Startup Script for macOS/Linux

echo "========================================"
echo "Python Chatbot - Startup Script"
echo "========================================"

# Check if backend exists
if [ ! -d "backend" ]; then
    echo "Error: backend folder not found!"
    exit 1
fi

# Change to backend directory
cd backend

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo ""
    echo "WARNING: .env file not found!"
    echo "Please create .env file in the backend folder with:"
    echo "OPENAI_API_KEY=your_api_key_here"
    echo "DOMAIN_TYPE=dental_clinic"
    echo ""
    read -p "Press Enter to exit..."
    exit 1
fi

# Check if venv exists
if [ ! -d "venv" ]; then
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created."
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

# Check if requirements are installed
if ! pip list | grep Flask > /dev/null; then
    echo ""
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

# Start the Flask application
echo ""
echo "========================================"
echo "Starting Chatbot Backend..."
echo "========================================"
echo ""
echo "Backend running at: http://localhost:5000"
echo "Frontend: Open frontend/index.html in your browser"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
