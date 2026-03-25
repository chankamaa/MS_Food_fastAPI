#!/bin/bash

# Food Ordering Microservices - Quick Start Script
# This script helps you start all services in separate terminal tabs/windows

echo "================================================"
echo "  Food Ordering System - Microservices Startup"
echo "================================================"
echo ""

# Check if we're in the correct directory
if [ ! -d "food-ordering-microservices" ]; then
    echo "Error: food-ordering-microservices directory not found!"
    echo "Please run this script from the project root directory."
    exit 1
fi

echo "Starting all microservices..."
echo ""
echo "This will open 5 terminal windows/tabs:"
echo "  1. Order Service (Port 8001)"
echo "  2. Menu Service (Port 8002)"
echo "  3. Customer Service (Port 8003)"
echo "  4. Payment Service (Port 8004)"
echo "  5. API Gateway (Port 8000)"
echo ""

# Detect OS and use appropriate terminal command
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    echo "Detected macOS - Opening Terminal tabs..."

    osascript -e 'tell application "Terminal"
        do script "cd \"'$(pwd)'/food-ordering-microservices/order-service\" && echo \"Starting Order Service on port 8001...\" && uvicorn main:app --reload --port 8001"
    end tell'

    osascript -e 'tell application "Terminal"
        do script "cd \"'$(pwd)'/food-ordering-microservices/menu-service\" && echo \"Starting Menu Service on port 8002...\" && uvicorn main:app --reload --port 8002"
    end tell'

    osascript -e 'tell application "Terminal"
        do script "cd \"'$(pwd)'/food-ordering-microservices/customer-service\" && echo \"Starting Customer Service on port 8003...\" && uvicorn main:app --reload --port 8003"
    end tell'

    osascript -e 'tell application "Terminal"
        do script "cd \"'$(pwd)'/food-ordering-microservices/payment-service\" && echo \"Starting Payment Service on port 8004...\" && uvicorn main:app --reload --port 8004"
    end tell'

    sleep 3

    osascript -e 'tell application "Terminal"
        do script "cd \"'$(pwd)'/food-ordering-microservices/api-gateway\" && echo \"Starting API Gateway on port 8000...\" && uvicorn main:app --reload --port 8000"
    end tell'

elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    # Linux
    echo "Detected Linux - Opening terminal windows..."

    gnome-terminal --tab --title="Order Service" -- bash -c "cd food-ordering-microservices/order-service && echo 'Starting Order Service on port 8001...' && uvicorn main:app --reload --port 8001; exec bash"
    gnome-terminal --tab --title="Menu Service" -- bash -c "cd food-ordering-microservices/menu-service && echo 'Starting Menu Service on port 8002...' && uvicorn main:app --reload --port 8002; exec bash"
    gnome-terminal --tab --title="Customer Service" -- bash -c "cd food-ordering-microservices/customer-service && echo 'Starting Customer Service on port 8003...' && uvicorn main:app --reload --port 8003; exec bash"
    gnome-terminal --tab --title="Payment Service" -- bash -c "cd food-ordering-microservices/payment-service && echo 'Starting Payment Service on port 8004...' && uvicorn main:app --reload --port 8004; exec bash"

    sleep 3

    gnome-terminal --tab --title="API Gateway" -- bash -c "cd food-ordering-microservices/api-gateway && echo 'Starting API Gateway on port 8000...' && uvicorn main:app --reload --port 8000; exec bash"

else
    echo "Unsupported OS. Please manually start services in separate terminals:"
    echo ""
    echo "Terminal 1:"
    echo "  cd food-ordering-microservices/order-service"
    echo "  uvicorn main:app --reload --port 8001"
    echo ""
    echo "Terminal 2:"
    echo "  cd food-ordering-microservices/menu-service"
    echo "  uvicorn main:app --reload --port 8002"
    echo ""
    echo "Terminal 3:"
    echo "  cd food-ordering-microservices/customer-service"
    echo "  uvicorn main:app --reload --port 8003"
    echo ""
    echo "Terminal 4:"
    echo "  cd food-ordering-microservices/payment-service"
    echo "  uvicorn main:app --reload --port 8004"
    echo ""
    echo "Terminal 5:"
    echo "  cd food-ordering-microservices/api-gateway"
    echo "  uvicorn main:app --reload --port 8000"
    exit 1
fi

echo ""
echo "================================================"
echo "All services are starting!"
echo "================================================"
echo ""
echo "Wait a few seconds, then access:"
echo "  • API Gateway: http://localhost:8000"
echo "  • Gateway Docs: http://localhost:8000/docs"
echo "  • Health Check: http://localhost:8000/health"
echo ""
echo "Individual Services:"
echo "  • Order Service: http://localhost:8001/docs"
echo "  • Menu Service: http://localhost:8002/docs"
echo "  • Customer Service: http://localhost:8003/docs"
echo "  • Payment Service: http://localhost:8004/docs"
echo ""
echo "To stop all services, close the terminal windows or press Ctrl+C in each."
echo "================================================"
