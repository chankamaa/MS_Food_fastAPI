# Online Food Ordering System - Microservices Architecture

A complete FastAPI-based microservices project for managing an online food ordering system. This MVP includes 4 independent microservices and 1 API Gateway for centralized access.

## 🏗️ Architecture Overview

```
food-ordering-microservices/
├── api-gateway/          # Port 8000 - Central API Gateway
├── order-service/        # Port 8001 - Order Management
├── menu-service/         # Port 8002 - Menu & Items Management
├── customer-service/     # Port 8003 - Customer Management
└── payment-service/      # Port 8004 - Payment Processing
```

## 📋 Services Overview

### 1. **Order Service** (Port 8001)
Manages customer orders with full lifecycle tracking.

**Fields:**
- `order_id` - Unique identifier
- `customer_id` - Reference to customer
- `items` - List of order items (item_id, name, quantity, price)
- `total_price` - Calculated total
- `status` - Order status (pending, confirmed, preparing, out_for_delivery, delivered, cancelled)

**Endpoints:**
- `GET /orders` - Get all orders (filter by customer_id, status)
- `GET /orders/{order_id}` - Get specific order
- `POST /orders` - Create new order
- `PUT /orders/{order_id}` - Update order
- `DELETE /orders/{order_id}` - Delete order
- `PATCH /orders/{order_id}/cancel` - Cancel order

### 2. **Menu Service** (Port 8002)
Manages food menu items and availability.

**Fields:**
- `item_id` - Unique identifier
- `name` - Item name
- `category` - Food category (Pizza, Burgers, Salads, Desserts, Pasta)
- `price` - Item price
- `available` - Availability status
- `description` - Item description

**Endpoints:**
- `GET /menu` - Get all menu items (filter by category, available)
- `GET /menu/{item_id}` - Get specific menu item
- `POST /menu` - Create new menu item
- `PUT /menu/{item_id}` - Update menu item
- `DELETE /menu/{item_id}` - Delete menu item
- `GET /menu/categories/list` - Get all categories

### 3. **Customer Service** (Port 8003)
Manages customer information and profiles.

**Fields:**
- `customer_id` - Unique identifier
- `name` - Customer name
- `email` - Email address (validated)
- `phone` - Phone number
- `created_at` - Registration timestamp

**Endpoints:**
- `GET /customers` - Get all customers
- `GET /customers/{customer_id}` - Get specific customer
- `POST /customers` - Create new customer
- `PUT /customers/{customer_id}` - Update customer
- `DELETE /customers/{customer_id}` - Delete customer

### 4. **Payment Service** (Port 8004)
Manages payment processing and transaction records.

**Fields:**
- `payment_id` - Unique identifier
- `order_id` - Reference to order
- `amount` - Payment amount
- `method` - Payment method (credit_card, debit_card, paypal, cash, digital_wallet)
- `status` - Payment status (pending, processing, completed, failed, refunded)
- `transaction_id` - Transaction reference

**Endpoints:**
- `GET /payments` - Get all payments (filter by order_id, status)
- `GET /payments/{payment_id}` - Get specific payment
- `POST /payments` - Create new payment
- `PUT /payments/{payment_id}` - Update payment
- `DELETE /payments/{payment_id}` - Delete payment
- `PATCH /payments/{payment_id}/process` - Process payment
- `PATCH /payments/{payment_id}/refund` - Refund payment

### 5. **API Gateway** (Port 8000)
Central reverse proxy for all microservices using httpx.

**Routes:**
- `/api/orders/*` → order-service
- `/api/menu/*` → menu-service
- `/api/customers/*` → customer-service
- `/api/payments/*` → payment-service

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation & Setup

#### **Step 1: Install Dependencies for Each Service**

Navigate to each service directory and install requirements:

```bash
# Install API Gateway dependencies
cd food-ordering-microservices/api-gateway
pip install -r requirements.txt

# Install Order Service dependencies
cd ../order-service
pip install -r requirements.txt

# Install Menu Service dependencies
cd ../menu-service
pip install -r requirements.txt

# Install Customer Service dependencies
cd ../customer-service
pip install -r requirements.txt

# Install Payment Service dependencies
cd ../payment-service
pip install -r requirements.txt
```

**OR** Install all at once (from project root):

```bash
pip install -r food-ordering-microservices/api-gateway/requirements.txt
pip install -r food-ordering-microservices/order-service/requirements.txt
pip install -r food-ordering-microservices/menu-service/requirements.txt
pip install -r food-ordering-microservices/customer-service/requirements.txt
pip install -r food-ordering-microservices/payment-service/requirements.txt
```

#### **Step 2: Start All Services**

Open **5 separate terminal windows** and run each service:

**Terminal 1 - Order Service:**
```bash
cd food-ordering-microservices/order-service
uvicorn main:app --reload --port 8001
```

**Terminal 2 - Menu Service:**
```bash
cd food-ordering-microservices/menu-service
uvicorn main:app --reload --port 8002
```

**Terminal 3 - Customer Service:**
```bash
cd food-ordering-microservices/customer-service
uvicorn main:app --reload --port 8003
```

**Terminal 4 - Payment Service:**
```bash
cd food-ordering-microservices/payment-service
uvicorn main:app --reload --port 8004
```

**Terminal 5 - API Gateway:**
```bash
cd food-ordering-microservices/api-gateway
uvicorn main:app --reload --port 8000
```

#### **Step 3: Verify All Services Are Running**

Visit the following URLs in your browser:

- **API Gateway:** http://localhost:8000/
- **Order Service:** http://localhost:8001/
- **Menu Service:** http://localhost:8002/
- **Customer Service:** http://localhost:8003/
- **Payment Service:** http://localhost:8004/

## 📚 API Documentation (Swagger UI)

Each service has its own interactive Swagger documentation:

### Direct Service Access:
- **Order Service Docs:** http://localhost:8001/docs
- **Menu Service Docs:** http://localhost:8002/docs
- **Customer Service Docs:** http://localhost:8003/docs
- **Payment Service Docs:** http://localhost:8004/docs

### Via API Gateway:
- **Gateway Docs:** http://localhost:8000/docs
- All endpoints accessible through gateway with `/api/*` prefix

## 🧪 Testing the System

### Option 1: Direct Service Access

**Get all menu items:**
```bash
curl http://localhost:8002/menu
```

**Get all customers:**
```bash
curl http://localhost:8003/customers
```

**Create a new order:**
```bash
curl -X POST http://localhost:8001/orders \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 1,
    "items": [
      {"item_id": 1, "item_name": "Margherita Pizza", "quantity": 2, "price": 12.99}
    ]
  }'
```

### Option 2: Via API Gateway

**Get all menu items through gateway:**
```bash
curl http://localhost:8000/api/menu
```

**Get all customers through gateway:**
```bash
curl http://localhost:8000/api/customers
```

**Create a new order through gateway:**
```bash
curl -X POST http://localhost:8000/api/orders \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 1,
    "items": [
      {"item_id": 1, "item_name": "Margherita Pizza", "quantity": 2, "price": 12.99}
    ]
  }'
```

### Option 3: Use Swagger UI

1. Go to http://localhost:8000/docs (API Gateway)
2. Expand any endpoint
3. Click "Try it out"
4. Fill in parameters
5. Click "Execute"

## 🔍 Health Check

Check the health of all services:

**Individual services:**
```bash
curl http://localhost:8001/health  # Order Service
curl http://localhost:8002/health  # Menu Service
curl http://localhost:8003/health  # Customer Service
curl http://localhost:8004/health  # Payment Service
```

**All services via Gateway:**
```bash
curl http://localhost:8000/health
```

This will return the health status of all backend services.

## 📦 Sample Data

Each service comes pre-loaded with sample data:

- **3 Customers** (John Doe, Jane Smith, Mike Johnson)
- **6 Menu Items** (Pizzas, Burgers, Salads, Desserts, Pasta)
- **3 Orders** (with different statuses)
- **3 Payments** (with various payment methods)

## ✨ Features

### All Services Include:
- ✅ Full CRUD operations (GET, POST, PUT, DELETE)
- ✅ In-memory database with sample data
- ✅ CORS middleware enabled
- ✅ Input validation using Pydantic models
- ✅ Error handling with meaningful messages
- ✅ Health check endpoints
- ✅ Clean, commented code
- ✅ Interactive Swagger documentation

### API Gateway Features:
- ✅ Async reverse proxy using httpx
- ✅ Centralized routing to all services
- ✅ Health monitoring of all backend services
- ✅ Error handling for service unavailability
- ✅ CORS support
- ✅ Aggregated service information

## 🎯 Complete Workflow Example

### 1. **Create a Customer**
```bash
curl -X POST http://localhost:8000/api/customers \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice Wong",
    "email": "alice.wong@email.com",
    "phone": "+1-555-0104"
  }'
```

### 2. **Browse Menu**
```bash
curl http://localhost:8000/api/menu?available=true
```

### 3. **Create an Order**
```bash
curl -X POST http://localhost:8000/api/orders \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 4,
    "items": [
      {"item_id": 1, "item_name": "Margherita Pizza", "quantity": 1, "price": 12.99},
      {"item_id": 5, "item_name": "Chocolate Brownie", "quantity": 2, "price": 5.99}
    ]
  }'
```

### 4. **Create Payment**
```bash
curl -X POST http://localhost:8000/api/payments \
  -H "Content-Type: application/json" \
  -d '{
    "order_id": 4,
    "amount": 24.97,
    "method": "credit_card"
  }'
```

### 5. **Process Payment**
```bash
curl -X PATCH http://localhost:8000/api/payments/4/process
```

### 6. **Update Order Status**
```bash
curl -X PUT http://localhost:8000/api/orders/4 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "confirmed"
  }'
```

## 🛠️ Technology Stack

- **Framework:** FastAPI 0.109.0
- **Server:** Uvicorn 0.27.0
- **Validation:** Pydantic 2.5.3
- **HTTP Client:** httpx 0.26.0 (API Gateway)
- **Database:** In-memory lists (No external DB required)

## 📝 Project Structure Details

```
food-ordering-microservices/
│
├── api-gateway/
│   ├── main.py                 # Gateway routing and proxy logic
│   └── requirements.txt        # httpx, fastapi, uvicorn
│
├── order-service/
│   ├── main.py                 # Order CRUD operations
│   └── requirements.txt        # fastapi, uvicorn, pydantic
│
├── menu-service/
│   ├── main.py                 # Menu CRUD operations
│   └── requirements.txt        # fastapi, uvicorn, pydantic
│
├── customer-service/
│   ├── main.py                 # Customer CRUD operations
│   └── requirements.txt        # fastapi, uvicorn, pydantic[email]
│
└── payment-service/
    ├── main.py                 # Payment CRUD operations
    └── requirements.txt        # fastapi, uvicorn, pydantic
```

## 🎓 Academic Submission Notes

This project demonstrates:

1. **Microservices Architecture** - Independently deployable services
2. **API Gateway Pattern** - Centralized entry point
3. **RESTful API Design** - Standard HTTP methods and status codes
4. **Service Communication** - Inter-service communication via HTTP
5. **Data Validation** - Using Pydantic models
6. **Error Handling** - Comprehensive exception management
7. **Documentation** - Auto-generated Swagger/OpenAPI docs
8. **CORS Configuration** - Proper middleware setup

## 🔧 Troubleshooting

**Problem: Port already in use**
```
Error: Address already in use
```
**Solution:** Kill the process using the port or use a different port:
```bash
# Find process on port (macOS/Linux)
lsof -i :8000
# Kill process
kill -9 <PID>
```

**Problem: Module not found**
```
ModuleNotFoundError: No module named 'fastapi'
```
**Solution:** Install requirements:
```bash
pip install -r requirements.txt
```

**Problem: Service not responding**
```
503 Service Unavailable
```
**Solution:** Ensure all backend services are running before starting the gateway.

## 📞 Support

For issues or questions related to this project, please refer to:
- FastAPI Documentation: https://fastapi.tiangolo.com/
- Uvicorn Documentation: https://www.uvicorn.org/

## 📄 License

This project is created for academic purposes as an MVP demonstration of microservices architecture.

---

**Built with FastAPI** 🚀 | **Python Microservices Architecture** 🏗️
