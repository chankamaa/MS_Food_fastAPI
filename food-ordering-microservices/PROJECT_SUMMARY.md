# Project Structure & Architecture

## 📁 Directory Structure

```
food-ordering-microservices/
│
├── README.md                      # Complete setup and usage guide
├── TESTING_GUIDE.md              # Comprehensive testing examples
├── start-all-services.sh         # Automated startup script
│
├── api-gateway/                  # PORT 8000
│   ├── main.py                   # Reverse proxy using httpx
│   └── requirements.txt          # fastapi, uvicorn, httpx
│
├── order-service/                # PORT 8001
│   ├── main.py                   # Order management CRUD
│   └── requirements.txt          # fastapi, uvicorn, pydantic
│
├── menu-service/                 # PORT 8002
│   ├── main.py                   # Menu items CRUD
│   └── requirements.txt          # fastapi, uvicorn, pydantic
│
├── customer-service/             # PORT 8003
│   ├── main.py                   # Customer management CRUD
│   └── requirements.txt          # fastapi, uvicorn, pydantic[email]
│
└── payment-service/              # PORT 8004
    ├── main.py                   # Payment processing CRUD
    └── requirements.txt          # fastapi, uvicorn, pydantic
```

## 🏗️ Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT / BROWSER                         │
│                    (curl, Postman, Web App)                      │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ HTTP Requests
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      API GATEWAY (Port 8000)                     │
│                                                                   │
│  • Routes: /api/orders/*, /api/menu/*,                          │
│            /api/customers/*, /api/payments/*                     │
│  • Reverse Proxy (httpx)                                        │
│  • CORS Enabled                                                 │
│  • Health Monitoring                                            │
└──────┬──────────┬──────────┬──────────┬──────────────────────────┘
       │          │           │          │
       │          │           │          │
   ┌───▼───┐  ┌──▼───┐  ┌────▼────┐  ┌─▼────────┐
   │8001   │  │8002  │  │8003     │  │8004      │
   │       │  │      │  │         │  │          │
┌──┴──────┴──┴──────┴──┴─────────┴──┴──────────┴─┐
│              MICROSERVICES LAYER                │
├─────────────────────────────────────────────────┤
│                                                  │
│  ┌──────────────┐  ┌──────────────┐            │
│  │Order Service │  │Menu Service  │            │
│  │  Port 8001   │  │  Port 8002   │            │
│  ├──────────────┤  ├──────────────┤            │
│  │• Orders CRUD │  │• Items CRUD  │            │
│  │• Status Mgmt │  │• Categories  │            │
│  │• Items Track │  │• Availability│            │
│  └──────────────┘  └──────────────┘            │
│                                                  │
│  ┌──────────────┐  ┌──────────────┐            │
│  │Customer Svc  │  │Payment Svc   │            │
│  │  Port 8003   │  │  Port 8004   │            │
│  ├──────────────┤  ├──────────────┤            │
│  │• Customers   │  │• Payments    │            │
│  │• Profiles    │  │• Transactions│            │
│  │• Contact Info│  │• Processing  │            │
│  └──────────────┘  └──────────────┘            │
│                                                  │
└──────────────────────────────────────────────────┘
                     │
                     ▼
        ┌─────────────────────┐
        │  IN-MEMORY DATABASE  │
        │   (Python Lists)     │
        │                      │
        │  • orders_db[]       │
        │  • menu_db[]         │
        │  • customers_db[]    │
        │  • payments_db[]     │
        └──────────────────────┘
```

## 🔄 Request Flow Example

### Example: Create Order via Gateway

```
1. Client → POST http://localhost:8000/api/orders
   {
     "customer_id": 1,
     "items": [{"item_id": 1, "item_name": "Pizza", "quantity": 2, "price": 12.99}]
   }

2. API Gateway → Receives request on /api/orders

3. Gateway → Proxies to http://localhost:8001/orders using httpx

4. Order Service → Validates request
                → Calculates total_price
                → Creates order in orders_db[]
                → Returns Order object

5. Gateway → Forwards response back to client

6. Client ← Receives 201 Created with order details
```

## 📊 Service Communication Matrix

```
┌──────────────┬─────────┬──────────┬─────────┬─────────┐
│   Service    │  Port   │  Routes  │  CRUD   │  CORS   │
├──────────────┼─────────┼──────────┼─────────┼─────────┤
│ API Gateway  │  8000   │  /api/*  │    -    │    ✓    │
│ Order Svc    │  8001   │ /orders  │    ✓    │    ✓    │
│ Menu Svc     │  8002   │ /menu    │    ✓    │    ✓    │
│ Customer Svc │  8003   │/customers│    ✓    │    ✓    │
│ Payment Svc  │  8004   │/payments │    ✓    │    ✓    │
└──────────────┴─────────┴──────────┴─────────┴─────────┘
```

## 🎯 Microservices Characteristics

### ✅ Independent Deployment
Each service runs as a separate process and can be started/stopped independently.

### ✅ In-Memory Data Persistence
Each service maintains its own in-memory database (Python lists) with sample data.

### ✅ RESTful APIs
All services follow REST principles with proper HTTP methods and status codes.

### ✅ API Gateway Pattern
Centralized entry point that routes requests to appropriate backend services.

### ✅ CORS Enabled
All services configured with CORS middleware for cross-origin requests.

### ✅ Auto Documentation
Every service has auto-generated Swagger/OpenAPI documentation at `/docs`.

## 📝 Data Models Summary

### Order Service
```python
Order {
  order_id: int
  customer_id: int
  items: List[OrderItem]  # [{item_id, item_name, quantity, price}]
  total_price: float
  status: OrderStatus     # pending, confirmed, preparing, etc.
  created_at: str
  updated_at: str
}
```

### Menu Service
```python
MenuItem {
  item_id: int
  name: str
  category: str           # Pizza, Burgers, Salads, etc.
  price: float
  available: bool
  description: str
  created_at: str
}
```

### Customer Service
```python
Customer {
  customer_id: int
  name: str
  email: EmailStr         # Validated email format
  phone: str
  created_at: str
}
```

### Payment Service
```python
Payment {
  payment_id: int
  order_id: int
  amount: float
  method: PaymentMethod   # credit_card, paypal, cash, etc.
  status: PaymentStatus   # pending, completed, failed, etc.
  transaction_id: str
  created_at: str
  updated_at: str
}
```

## 🚦 Startup Sequence

**Recommended Order:**

1. **Start Backend Services First** (any order):
   - Order Service (8001)
   - Menu Service (8002)
   - Customer Service (8003)
   - Payment Service (8004)

2. **Wait 2-3 seconds** for services to initialize

3. **Start API Gateway Last** (8000):
   - Ensures all backend services are available
   - Health check can verify all connections

**Quick Start:**
```bash
./start-all-services.sh
```

## 🔐 Security Features

- ✅ Email validation (Customer Service)
- ✅ Input validation via Pydantic models
- ✅ CORS middleware configuration
- ✅ Error handling with appropriate HTTP status codes
- ✅ Request/Response type validation

## 📚 Technology Stack

| Component       | Technology    | Version |
|----------------|---------------|---------|
| Framework      | FastAPI       | 0.109.0 |
| Server         | Uvicorn       | 0.27.0  |
| Validation     | Pydantic      | 2.5.3   |
| HTTP Client    | httpx         | 0.26.0  |
| Language       | Python        | 3.8+    |
| Database       | In-Memory     | Lists   |

## 🎓 Key Learning Outcomes

This project demonstrates:

1. **Microservices Architecture**
   - Service decomposition by business capability
   - Independent deployment and scaling
   - Service isolation

2. **API Gateway Pattern**
   - Centralized routing and reverse proxy
   - Service abstraction
   - Single entry point

3. **RESTful API Design**
   - Resource-based URLs
   - Proper HTTP methods (GET, POST, PUT, DELETE, PATCH)
   - Appropriate status codes

4. **FastAPI Best Practices**
   - Pydantic models for validation
   - Dependency injection ready
   - Auto-generated documentation
   - Async/await support

5. **Service Communication**
   - HTTP-based inter-service communication
   - Async requests using httpx
   - Error handling for service failures

## 🌟 Features Implemented

### Core CRUD Operations
- ✅ Create (POST)
- ✅ Read All (GET)
- ✅ Read One (GET /{id})
- ✅ Update (PUT)
- ✅ Delete (DELETE)

### Advanced Features
- ✅ Query parameter filtering
- ✅ Status management (Orders, Payments)
- ✅ Business logic validation
- ✅ Health check endpoints
- ✅ Additional operations (cancel, process, refund)

### Gateway Features
- ✅ Reverse proxy routing
- ✅ All-service health monitoring
- ✅ Error handling and status codes
- ✅ CORS support
- ✅ Service abstraction

## 📊 Sample Data Included

- **3 Customers** - Fully detailed profiles
- **6 Menu Items** - Various categories and prices
- **3 Orders** - Different statuses and items
- **3 Payments** - Multiple payment methods

## 🎯 Perfect For

- ✅ Academic assignments and projects
- ✅ Learning microservices architecture
- ✅ FastAPI framework practice
- ✅ API design and development
- ✅ Portfolio demonstrations
- ✅ Interview preparation

---

**Ready to run! Follow the README.md for setup instructions.**
