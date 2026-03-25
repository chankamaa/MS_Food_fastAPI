"""
Customer Service - FastAPI Microservice
Manages customer information for the Online Food Ordering System
Port: 8003
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

app = FastAPI(
    title="Customer Service",
    description="Manages customer information and profiles",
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

# Pydantic Models
class Customer(BaseModel):
    customer_id: int
    name: str
    email: EmailStr
    phone: str
    created_at: Optional[str] = None

class CustomerCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str

class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

# In-memory database with sample data
customers_db: List[Customer] = [
    Customer(
        customer_id=1,
        name="John Doe",
        email="john.doe@email.com",
        phone="+1-555-0101",
        created_at="2026-03-20T10:00:00"
    ),
    Customer(
        customer_id=2,
        name="Jane Smith",
        email="jane.smith@email.com",
        phone="+1-555-0102",
        created_at="2026-03-21T14:30:00"
    ),
    Customer(
        customer_id=3,
        name="Mike Johnson",
        email="mike.johnson@email.com",
        phone="+1-555-0103",
        created_at="2026-03-22T09:15:00"
    ),
]

# Counter for generating unique IDs
customer_id_counter = 4

# Root endpoint
@app.get("/")
def read_root():
    return {
        "service": "Customer Service",
        "status": "running",
        "port": 8003,
        "docs": "/docs"
    }

# GET all customers
@app.get("/customers", response_model=List[Customer])
def get_all_customers():
    """
    Retrieve all customers from the database
    """
    return customers_db

# GET customer by ID
@app.get("/customers/{customer_id}", response_model=Customer)
def get_customer_by_id(customer_id: int):
    """
    Retrieve a specific customer by their ID
    """
    for customer in customers_db:
        if customer.customer_id == customer_id:
            return customer
    raise HTTPException(status_code=404, detail=f"Customer with ID {customer_id} not found")

# POST create new customer
@app.post("/customers", response_model=Customer, status_code=201)
def create_customer(customer: CustomerCreate):
    """
    Create a new customer record
    """
    global customer_id_counter

    # Check if email already exists
    for existing_customer in customers_db:
        if existing_customer.email == customer.email:
            raise HTTPException(status_code=400, detail="Customer with this email already exists")

    new_customer = Customer(
        customer_id=customer_id_counter,
        name=customer.name,
        email=customer.email,
        phone=customer.phone,
        created_at=datetime.now().isoformat()
    )

    customers_db.append(new_customer)
    customer_id_counter += 1

    return new_customer

# PUT update customer
@app.put("/customers/{customer_id}", response_model=Customer)
def update_customer(customer_id: int, customer_update: CustomerUpdate):
    """
    Update an existing customer's information
    """
    for idx, customer in enumerate(customers_db):
        if customer.customer_id == customer_id:
            # Update only provided fields
            if customer_update.name is not None:
                customer.name = customer_update.name
            if customer_update.email is not None:
                # Check if new email already exists for another customer
                for other_customer in customers_db:
                    if other_customer.customer_id != customer_id and other_customer.email == customer_update.email:
                        raise HTTPException(status_code=400, detail="Email already in use by another customer")
                customer.email = customer_update.email
            if customer_update.phone is not None:
                customer.phone = customer_update.phone

            customers_db[idx] = customer
            return customer

    raise HTTPException(status_code=404, detail=f"Customer with ID {customer_id} not found")

# DELETE customer
@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: int):
    """
    Delete a customer from the database
    """
    for idx, customer in enumerate(customers_db):
        if customer.customer_id == customer_id:
            deleted_customer = customers_db.pop(idx)
            return {
                "message": "Customer deleted successfully",
                "deleted_customer": deleted_customer
            }

    raise HTTPException(status_code=404, detail=f"Customer with ID {customer_id} not found")

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "customer-service",
        "total_customers": len(customers_db)
    }
