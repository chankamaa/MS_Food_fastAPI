# Quick Testing Guide - Food Ordering System

## Prerequisites
Before testing, ensure all 5 services are running:
- Order Service: http://localhost:8001
- Menu Service: http://localhost:8002
- Customer Service: http://localhost:8003
- Payment Service: http://localhost:8004
- API Gateway: http://localhost:8000

## 1️⃣ Customer Service Tests

### Get all customers
```bash
curl http://localhost:8000/api/customers
```

### Get customer by ID
```bash
curl http://localhost:8000/api/customers/1
```

### Create a new customer
```bash
curl -X POST http://localhost:8000/api/customers \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Sarah Johnson",
    "email": "sarah.johnson@email.com",
    "phone": "+1-555-0105"
  }'
```

### Update a customer
```bash
curl -X PUT http://localhost:8000/api/customers/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe Updated",
    "phone": "+1-555-9999"
  }'
```

### Delete a customer
```bash
curl -X DELETE http://localhost:8000/api/customers/3
```

---

## 2️⃣ Menu Service Tests

### Get all menu items
```bash
curl http://localhost:8000/api/menu
```

### Get menu items by category
```bash
curl "http://localhost:8000/api/menu?category=Pizza"
```

### Get only available items
```bash
curl "http://localhost:8000/api/menu?available=true"
```

### Get menu item by ID
```bash
curl http://localhost:8000/api/menu/1
```

### Create a new menu item
```bash
curl -X POST http://localhost:8000/api/menu \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Veggie Supreme Pizza",
    "category": "Pizza",
    "price": 13.99,
    "available": true,
    "description": "Loaded with fresh vegetables and cheese"
  }'
```

### Update menu item availability
```bash
curl -X PUT http://localhost:8000/api/menu/6 \
  -H "Content-Type: application/json" \
  -d '{
    "available": true
  }'
```

### Update menu item price
```bash
curl -X PUT http://localhost:8000/api/menu/1 \
  -H "Content-Type: application/json" \
  -d '{
    "price": 13.99
  }'
```

### Delete a menu item
```bash
curl -X DELETE http://localhost:8000/api/menu/6
```

### Get all categories
```bash
curl http://localhost:8000/api/menu/categories/list
```

---

## 3️⃣ Order Service Tests

### Get all orders
```bash
curl http://localhost:8000/api/orders
```

### Get orders by customer
```bash
curl "http://localhost:8000/api/orders?customer_id=1"
```

### Get orders by status
```bash
curl "http://localhost:8000/api/orders?status=pending"
```

### Get order by ID
```bash
curl http://localhost:8000/api/orders/1
```

### Create a new order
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
      },
      {
        "item_id": 5,
        "item_name": "Chocolate Brownie",
        "quantity": 1,
        "price": 5.99
      }
    ]
  }'
```

### Update order status
```bash
curl -X PUT http://localhost:8000/api/orders/3 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "confirmed"
  }'
```

### Update order items
```bash
curl -X PUT http://localhost:8000/api/orders/3 \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {
        "item_id": 1,
        "item_name": "Margherita Pizza",
        "quantity": 3,
        "price": 12.99
      }
    ]
  }'
```

### Cancel an order
```bash
curl -X PATCH http://localhost:8000/api/orders/3/cancel
```

### Delete an order
```bash
curl -X DELETE http://localhost:8000/api/orders/3
```

---

## 4️⃣ Payment Service Tests

### Get all payments
```bash
curl http://localhost:8000/api/payments
```

### Get payments by order
```bash
curl "http://localhost:8000/api/payments?order_id=1"
```

### Get payments by status
```bash
curl "http://localhost:8000/api/payments?status=completed"
```

### Get payment by ID
```bash
curl http://localhost:8000/api/payments/1
```

### Create a new payment
```bash
curl -X POST http://localhost:8000/api/payments \
  -H "Content-Type: application/json" \
  -d '{
    "order_id": 4,
    "amount": 31.97,
    "method": "credit_card"
  }'
```

### Update payment method
```bash
curl -X PUT http://localhost:8000/api/payments/3 \
  -H "Content-Type: application/json" \
  -d '{
    "method": "digital_wallet"
  }'
```

### Process a pending payment
```bash
curl -X PATCH http://localhost:8000/api/payments/3/process
```

### Refund a completed payment
```bash
curl -X PATCH http://localhost:8000/api/payments/1/refund
```

### Delete a payment
```bash
curl -X DELETE http://localhost:8000/api/payments/3
```

---

## 5️⃣ System Health Tests

### Check API Gateway health
```bash
curl http://localhost:8000/health
```

### Check individual service health
```bash
curl http://localhost:8001/health  # Order Service
curl http://localhost:8002/health  # Menu Service
curl http://localhost:8003/health  # Customer Service
curl http://localhost:8004/health  # Payment Service
```

---

## 🔄 Complete Workflow Test

### Step 1: Create a customer
```bash
curl -X POST http://localhost:8000/api/customers \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test.user@email.com",
    "phone": "+1-555-0199"
  }'
```
**Response:** Note the `customer_id` (e.g., 4)

### Step 2: Browse available menu items
```bash
curl "http://localhost:8000/api/menu?available=true"
```
**Response:** List of available items with their IDs and prices

### Step 3: Create an order
```bash
curl -X POST http://localhost:8000/api/orders \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 4,
    "items": [
      {"item_id": 1, "item_name": "Margherita Pizza", "quantity": 2, "price": 12.99},
      {"item_id": 3, "item_name": "Caesar Salad", "quantity": 1, "price": 7.99}
    ]
  }'
```
**Response:** Note the `order_id` and `total_price` (e.g., order_id: 4, total: 33.97)

### Step 4: Create a payment
```bash
curl -X POST http://localhost:8000/api/payments \
  -H "Content-Type: application/json" \
  -d '{
    "order_id": 4,
    "amount": 33.97,
    "method": "credit_card"
  }'
```
**Response:** Note the `payment_id` (e.g., 4) and `transaction_id`

### Step 5: Process the payment
```bash
curl -X PATCH http://localhost:8000/api/payments/4/process
```
**Response:** Payment status changes to "completed"

### Step 6: Update order status
```bash
curl -X PUT http://localhost:8000/api/orders/4 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "confirmed"
  }'
```

### Step 7: Track order progress
```bash
curl http://localhost:8000/api/orders/4
```

### Step 8: Update to "preparing"
```bash
curl -X PUT http://localhost:8000/api/orders/4 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "preparing"
  }'
```

### Step 9: Update to "out_for_delivery"
```bash
curl -X PUT http://localhost:8000/api/orders/4 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "out_for_delivery"
  }'
```

### Step 10: Complete the order
```bash
curl -X PUT http://localhost:8000/api/orders/4 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "delivered"
  }'
```

### Step 11: View complete order history for customer
```bash
curl "http://localhost:8000/api/orders?customer_id=4"
```

### Step 12: View payment history
```bash
curl "http://localhost:8000/api/payments?order_id=4"
```

---

## 🔍 Using Swagger UI (Recommended for Easy Testing)

Instead of using curl commands, you can use the built-in Swagger UI:

1. **Open API Gateway Swagger:** http://localhost:8000/docs
2. **Click on any endpoint** to expand it
3. **Click "Try it out"**
4. **Fill in the request body** (for POST/PUT requests)
5. **Click "Execute"**
6. **View the response** below

### Swagger UI for Individual Services:
- Order Service: http://localhost:8001/docs
- Menu Service: http://localhost:8002/docs
- Customer Service: http://localhost:8003/docs
- Payment Service: http://localhost:8004/docs

---

## 📊 Expected Results

### Successful Responses:
- **GET requests:** Status 200, returns data
- **POST requests:** Status 201, returns created resource
- **PUT requests:** Status 200, returns updated resource
- **DELETE requests:** Status 200, returns confirmation message
- **PATCH requests:** Status 200, returns updated resource

### Error Responses:
- **404:** Resource not found
- **400:** Bad request (validation error)
- **503:** Service unavailable (backend service down)

---

## 🎯 Testing Tips

1. **Start with health checks** to ensure all services are running
2. **Use Swagger UI** for interactive testing - it's easier than curl
3. **Test the happy path first** (create → update → delete)
4. **Test error cases** (invalid IDs, missing fields, etc.)
5. **Test via both direct service access and API gateway**
6. **Verify data persistence** within the same session (in-memory DB)

---

## 🐛 Debugging Tips

If a request fails:
1. Check if all services are running
2. Verify the request body format (JSON)
3. Check the service logs in the terminal
4. Use `/health` endpoint to verify service connectivity
5. Try the request in Swagger UI to see detailed error messages

---

**Happy Testing! 🚀**
