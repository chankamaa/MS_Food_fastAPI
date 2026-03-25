"""
Order Service - FastAPI Microservice
Manages customer orders for the Online Food Ordering System
Port: 8001
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from enum import Enum

app = FastAPI(
    title="Order Service",
    description="Manages customer orders and order lifecycle",
    version="1.0.0"
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Enums
class OrderStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PREPARING = "preparing"
    OUT_FOR_DELIVERY = "out_for_delivery"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

# Pydantic Models
class OrderItem(BaseModel):
    item_id: int
    item_name: str
    quantity: int
    price: float

class Order(BaseModel):
    order_id: int
    customer_id: int
    items: List[OrderItem]
    total_price: float
    status: OrderStatus
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

class OrderCreate(BaseModel):
    customer_id: int
    items: List[OrderItem]

class OrderUpdate(BaseModel):
    items: Optional[List[OrderItem]] = None
    status: Optional[OrderStatus] = None

# In-memory database with sample data
orders_db: List[Order] = [
    Order(
        order_id=1,
        customer_id=1,
        items=[
            OrderItem(item_id=1, item_name="Margherita Pizza", quantity=2, price=12.99),
            OrderItem(item_id=5, item_name="Chocolate Brownie", quantity=1, price=5.99)
        ],
        total_price=31.97,
        status=OrderStatus.DELIVERED,
        created_at="2026-03-24T11:30:00",
        updated_at="2026-03-24T12:45:00"
    ),
    Order(
        order_id=2,
        customer_id=2,
        items=[
            OrderItem(item_id=2, item_name="Chicken Burger", quantity=1, price=9.99),
            OrderItem(item_id=3, item_name="Caesar Salad", quantity=1, price=7.99)
        ],
        total_price=17.98,
        status=OrderStatus.OUT_FOR_DELIVERY,
        created_at="2026-03-25T10:15:00",
        updated_at="2026-03-25T10:45:00"
    ),
    Order(
        order_id=3,
        customer_id=3,
        items=[
            OrderItem(item_id=4, item_name="Pepperoni Pizza", quantity=1, price=14.99)
        ],
        total_price=14.99,
        status=OrderStatus.PREPARING,
        created_at="2026-03-25T11:00:00",
        updated_at="2026-03-25T11:00:00"
    ),
]

# Counter for generating unique IDs
order_id_counter = 4

# Root endpoint
@app.get("/")
def read_root():
    return {
        "service": "Order Service",
        "status": "running",
        "port": 8001,
        "docs": "/docs"
    }

# GET all orders
@app.get("/orders", response_model=List[Order])
def get_all_orders(customer_id: Optional[int] = None, status: Optional[OrderStatus] = None):
    """
    Retrieve all orders with optional filtering by customer_id and status
    """
    filtered_orders = orders_db

    if customer_id is not None:
        filtered_orders = [order for order in filtered_orders if order.customer_id == customer_id]

    if status is not None:
        filtered_orders = [order for order in filtered_orders if order.status == status]

    return filtered_orders

# GET order by ID
@app.get("/orders/{order_id}", response_model=Order)
def get_order_by_id(order_id: int):
    """
    Retrieve a specific order by its ID
    """
    for order in orders_db:
        if order.order_id == order_id:
            return order
    raise HTTPException(status_code=404, detail=f"Order with ID {order_id} not found")

# POST create new order
@app.post("/orders", response_model=Order, status_code=201)
def create_order(order: OrderCreate):
    """
    Create a new order
    """
    global order_id_counter

    # Validate that items list is not empty
    if not order.items or len(order.items) == 0:
        raise HTTPException(status_code=400, detail="Order must contain at least one item")

    # Calculate total price
    total_price = sum(item.quantity * item.price for item in order.items)

    # Validate quantities
    for item in order.items:
        if item.quantity <= 0:
            raise HTTPException(status_code=400, detail="Item quantity must be greater than 0")
        if item.price < 0:
            raise HTTPException(status_code=400, detail="Item price cannot be negative")

    new_order = Order(
        order_id=order_id_counter,
        customer_id=order.customer_id,
        items=order.items,
        total_price=round(total_price, 2),
        status=OrderStatus.PENDING,
        created_at=datetime.now().isoformat(),
        updated_at=datetime.now().isoformat()
    )

    orders_db.append(new_order)
    order_id_counter += 1

    return new_order

# PUT update order
@app.put("/orders/{order_id}", response_model=Order)
def update_order(order_id: int, order_update: OrderUpdate):
    """
    Update an existing order's information
    """
    for idx, order in enumerate(orders_db):
        if order.order_id == order_id:
            # Check if order can be updated based on status
            if order.status in [OrderStatus.DELIVERED, OrderStatus.CANCELLED]:
                raise HTTPException(
                    status_code=400,
                    detail=f"Cannot update order with status '{order.status}'"
                )

            # Update items if provided
            if order_update.items is not None:
                if len(order_update.items) == 0:
                    raise HTTPException(status_code=400, detail="Order must contain at least one item")

                # Validate quantities and prices
                for item in order_update.items:
                    if item.quantity <= 0:
                        raise HTTPException(status_code=400, detail="Item quantity must be greater than 0")
                    if item.price < 0:
                        raise HTTPException(status_code=400, detail="Item price cannot be negative")

                order.items = order_update.items
                # Recalculate total price
                order.total_price = round(sum(item.quantity * item.price for item in order.items), 2)

            # Update status if provided
            if order_update.status is not None:
                order.status = order_update.status

            order.updated_at = datetime.now().isoformat()
            orders_db[idx] = order
            return order

    raise HTTPException(status_code=404, detail=f"Order with ID {order_id} not found")

# DELETE order
@app.delete("/orders/{order_id}")
def delete_order(order_id: int):
    """
    Delete/Cancel an order from the database
    """
    for idx, order in enumerate(orders_db):
        if order.order_id == order_id:
            # Instead of completely deleting, mark as cancelled if not already delivered
            if order.status == OrderStatus.DELIVERED:
                raise HTTPException(
                    status_code=400,
                    detail="Cannot delete a delivered order"
                )

            deleted_order = orders_db.pop(idx)
            return {
                "message": "Order deleted successfully",
                "deleted_order": deleted_order
            }

    raise HTTPException(status_code=404, detail=f"Order with ID {order_id} not found")

# PATCH cancel order (alternative to delete)
@app.patch("/orders/{order_id}/cancel")
def cancel_order(order_id: int):
    """
    Cancel an order by setting its status to cancelled
    """
    for idx, order in enumerate(orders_db):
        if order.order_id == order_id:
            if order.status in [OrderStatus.DELIVERED, OrderStatus.CANCELLED]:
                raise HTTPException(
                    status_code=400,
                    detail=f"Cannot cancel order with status '{order.status}'"
                )

            order.status = OrderStatus.CANCELLED
            order.updated_at = datetime.now().isoformat()
            orders_db[idx] = order

            return {
                "message": "Order cancelled successfully",
                "order": order
            }

    raise HTTPException(status_code=404, detail=f"Order with ID {order_id} not found")

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "order-service",
        "total_orders": len(orders_db),
        "pending_orders": len([o for o in orders_db if o.status == OrderStatus.PENDING]),
        "active_orders": len([o for o in orders_db if o.status in [OrderStatus.CONFIRMED, OrderStatus.PREPARING, OrderStatus.OUT_FOR_DELIVERY]])
    }
