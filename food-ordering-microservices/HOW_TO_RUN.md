# 🚀 How to Run the Food Ordering Microservices Project

This guide will walk you through running the Online Food Ordering System step-by-step.

---

## 📋 Prerequisites

Before you start, make sure you have:
- **Python 3.8+** installed (Python 3.13 is supported)
- **pip** (Python package manager)
- **Terminal/Command Prompt** access

---

## ⚡ Quick Start Guide

### **Step 1: Navigate to the Project Directory**

Open your terminal and navigate to the project folder:

```bash
cd food-ordering-microservices
```

---

### **Step 2: Install Dependencies**

Install all required Python packages for each service:

```bash
# Install API Gateway dependencies
pip install -r api-gateway/requirements.txt

# Install Order Service dependencies
pip install -r order-service/requirements.txt

# Install Menu Service dependencies
pip install -r menu-service/requirements.txt

# Install Customer Service dependencies
pip install -r customer-service/requirements.txt

# Install Payment Service dependencies
pip install -r payment-service/requirements.txt
```

**Wait for all installations to complete.** You should see messages like "Successfully installed..."

---

### **Step 3: Start All Services**

You need to open **5 separate terminal windows or tabs** and run one service in each.

> **💡 Tip:** Start the 4 backend services first, then start the API Gateway last.

---

#### **Terminal 1 - Order Service (Port 8001)**

```bash
cd food-ordering-microservices/order-service
uvicorn main:app --reload --port 8001
```

**✅ Success Message:**
```
INFO:     Uvicorn running on http://127.0.0.1:8001 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

---

#### **Terminal 2 - Menu Service (Port 8002)**

```bash
cd food-ordering-microservices/menu-service
uvicorn main:app --reload --port 8002
```

**✅ Success Message:**
```
INFO:     Uvicorn running on http://127.0.0.1:8002 (Press CTRL+C to quit)
```

---

#### **Terminal 3 - Customer Service (Port 8003)**

```bash
cd food-ordering-microservices/customer-service
uvicorn main:app --reload --port 8003
```

**✅ Success Message:**
```
INFO:     Uvicorn running on http://127.0.0.1:8003 (Press CTRL+C to quit)
```

---

#### **Terminal 4 - Payment Service (Port 8004)**

```bash
cd food-ordering-microservices/payment-service
uvicorn main:app --reload --port 8004
```

**✅ Success Message:**
```
INFO:     Uvicorn running on http://127.0.0.1:8004 (Press CTRL+C to quit)
```

---

#### **Terminal 5 - API Gateway (Port 8000) - START THIS LAST**

```bash
cd food-ordering-microservices/api-gateway
uvicorn main:app --reload --port 8000
```

**✅ Success Message:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

---

## ✅ Step 4: Verify Everything is Running

### **Check in Your Web Browser:**

Open your browser and visit the following URLs:

1. **API Gateway:** http://localhost:8000
   - Should show: `{"service": "API Gateway", "status": "running", ...}`

2. **Order Service:** http://localhost:8001
   - Should show: `{"service": "Order Service", "status": "running", ...}`

3. **Menu Service:** http://localhost:8002
   - Should show: `{"service": "Menu Service", "status": "running", ...}`

4. **Customer Service:** http://localhost:8003
   - Should show: `{"service": "Customer Service", "status": "running", ...}`

5. **Payment Service:** http://localhost:8004
   - Should show: `{"service": "Payment Service", "status": "running", ...}`

### **Check Health Status:**

Visit: **http://localhost:8000/health**

You should see all services reporting as "healthy":

```json
{
  "gateway": "healthy",
  "all_services_healthy": true,
  "services": {
    "order": {"status": "healthy", ...},
    "menu": {"status": "healthy", ...},
    "customer": {"status": "healthy", ...},
    "payment": {"status": "healthy", ...}
  }
}
```

---

## 🎯 Step 5: Test the System

### **Option 1: Use Swagger UI (Recommended)**

Swagger UI provides an interactive interface to test all endpoints.

1. Open: **http://localhost:8000/docs**
2. You'll see all available API endpoints
3. Click on any endpoint (e.g., `GET /api/menu`)
4. Click **"Try it out"**
5. Click **"Execute"**
6. View the response below

### **Option 2: Use cURL (Command Line)**

Open a new terminal and try these commands:

```bash
# Get all menu items
curl http://localhost:8000/api/menu

# Get all customers
curl http://localhost:8000/api/customers

# Get all orders
curl http://localhost:8000/api/orders

# Get all payments
curl http://localhost:8000/api/payments
```

### **Option 3: Use Postman or Any API Client**

Import the base URL: `http://localhost:8000`

Test endpoints like:
- `GET http://localhost:8000/api/menu`
- `GET http://localhost:8000/api/customers`
- `POST http://localhost:8000/api/orders`

---

## 📚 Access Interactive Documentation

Each service has its own Swagger documentation:

### **Via API Gateway:**
- **Gateway Docs:** http://localhost:8000/docs
- **Gateway ReDoc:** http://localhost:8000/redoc

### **Direct Service Access:**
- **Order Service Docs:** http://localhost:8001/docs
- **Menu Service Docs:** http://localhost:8002/docs
- **Customer Service Docs:** http://localhost:8003/docs
- **Payment Service Docs:** http://localhost:8004/docs

---

## 🛑 How to Stop the Services

To stop any service:

1. Go to the terminal window where the service is running
2. Press **`Ctrl + C`** (or `Cmd + C` on Mac)
3. Wait for the service to shut down
4. Repeat for all 5 services

---

## 🔄 Complete Workflow Example

Once all services are running, try this complete workflow:

### **1. Create a Customer**
```bash
curl -X POST http://localhost:8000/api/customers \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "phone": "+1-555-0199"
  }'
```

### **2. Browse Menu**
```bash
curl http://localhost:8000/api/menu
```

### **3. Create an Order**
```bash
curl -X POST http://localhost:8000/api/orders \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 1,
    "items": [
      {
        "item_id": 1,
        "item_name": "Margherita Pizza",
        "quantity": 2,
        "price": 12.99
      }
    ]
  }'
```

### **4. Create a Payment**
```bash
curl -X POST http://localhost:8000/api/payments \
  -H "Content-Type: application/json" \
  -d '{
    "order_id": 1,
    "amount": 25.98,
    "method": "credit_card"
  }'
```

### **5. Process Payment**
```bash
curl -X PATCH http://localhost:8000/api/payments/1/process
```

---

## 🐛 Troubleshooting

### **Problem: "Port already in use"**

**Error:**
```
Error: [Errno 48] Address already in use
```

**Solution:**
```bash
# Find process using the port (macOS/Linux)
lsof -i :8000

# Kill the process
kill -9 <PID>

# Or use a different port
uvicorn main:app --reload --port 8005
```

---

### **Problem: "Module not found"**

**Error:**
```
ModuleNotFoundError: No module named 'fastapi'
```

**Solution:**
```bash
# Make sure you're in the right directory
cd food-ordering-microservices

# Reinstall dependencies
pip install -r api-gateway/requirements.txt
pip install -r order-service/requirements.txt
pip install -r menu-service/requirements.txt
pip install -r customer-service/requirements.txt
pip install -r payment-service/requirements.txt
```

---

### **Problem: "Connection refused" from API Gateway**

**Error:**
```
503 Service Unavailable
```

**Solution:**
- Make sure ALL 4 backend services (ports 8001-8004) are running BEFORE starting the API Gateway
- Check http://localhost:8000/health to see which services are down
- Restart the services that are not responding

---

### **Problem: Services won't start with Python 3.13**

**Error:**
```
Failed building wheel for pydantic-core
```

**Solution:**
The requirements have been updated to support Python 3.13. Make sure you have the latest requirements files:
```bash
# Check your requirements files show:
# fastapi>=0.110.0
# pydantic>=2.6.0

# Update if needed
pip install --upgrade fastapi pydantic uvicorn
```

---

## 📊 Service Ports Summary

| Service | Port | URL | Documentation |
|---------|------|-----|---------------|
| API Gateway | 8000 | http://localhost:8000 | http://localhost:8000/docs |
| Order Service | 8001 | http://localhost:8001 | http://localhost:8001/docs |
| Menu Service | 8002 | http://localhost:8002 | http://localhost:8002/docs |
| Customer Service | 8003 | http://localhost:8003 | http://localhost:8003/docs |
| Payment Service | 8004 | http://localhost:8004 | http://localhost:8004/docs |

---

## 💡 Tips for Running the Project

1. **Always start backend services (8001-8004) before the API Gateway (8000)**
2. **Keep all 5 terminal windows open while the system is running**
3. **Use Swagger UI (http://localhost:8000/docs) for easy testing**
4. **Check /health endpoint if something isn't working**
5. **Each service has sample data pre-loaded for testing**
6. **Data is stored in-memory, so it resets when you restart services**

---

## 🎓 For Academic Submission

### **Demonstration Steps:**

1. **Show all services running** - Display all 5 terminal windows
2. **Open Swagger UI** - Navigate to http://localhost:8000/docs
3. **Test CRUD operations** - Demonstrate GET, POST, PUT, DELETE
4. **Show health check** - Display http://localhost:8000/health
5. **Explain architecture** - Reference PROJECT_SUMMARY.md

### **Screenshot Checklist:**

- ✅ All 5 terminal windows showing services running
- ✅ Swagger UI at http://localhost:8000/docs
- ✅ Health check showing all services healthy
- ✅ Sample API responses (GET requests)
- ✅ Create operation (POST request)
- ✅ Update operation (PUT request)

---

## 📖 Additional Resources

- **Testing Guide:** See `TESTING_GUIDE.md` for comprehensive testing examples
- **Project Overview:** See `PROJECT_SUMMARY.md` for architecture details
- **Full Documentation:** See `README.md` for complete project information

---

## ✅ Quick Checklist

Before submitting or demonstrating your project:

- [ ] All dependencies installed successfully
- [ ] All 5 services start without errors
- [ ] Can access http://localhost:8000 in browser
- [ ] Swagger UI loads at http://localhost:8000/docs
- [ ] Health check shows all services healthy
- [ ] Can perform GET requests successfully
- [ ] Can perform POST requests successfully
- [ ] Can perform PUT requests successfully
- [ ] Can perform DELETE requests successfully
- [ ] Screenshots/recordings captured

---

**🎉 That's it! Your Food Ordering Microservices System is now running!**

For detailed testing examples, check out `TESTING_GUIDE.md`.
