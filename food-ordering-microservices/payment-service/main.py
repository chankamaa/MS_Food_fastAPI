"""
Payment Service - FastAPI Microservice
Manages payments and transactions for the Online Food Ordering System
Port: 8004
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from enum import Enum

app = FastAPI(
    title="Payment Service",
    description="Manages payment processing and transaction records",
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
class PaymentMethod(str, Enum):
    CREDIT_CARD = "credit_card"
    DEBIT_CARD = "debit_card"
    PAYPAL = "paypal"
    CASH = "cash"
    DIGITAL_WALLET = "digital_wallet"

class PaymentStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"

# Pydantic Models
class Payment(BaseModel):
    payment_id: int
    order_id: int
    amount: float
    method: PaymentMethod
    status: PaymentStatus
    transaction_id: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

class PaymentCreate(BaseModel):
    order_id: int
    amount: float
    method: PaymentMethod
    transaction_id: Optional[str] = None

class PaymentUpdate(BaseModel):
    amount: Optional[float] = None
    method: Optional[PaymentMethod] = None
    status: Optional[PaymentStatus] = None
    transaction_id: Optional[str] = None

# In-memory database with sample data
payments_db: List[Payment] = [
    Payment(
        payment_id=1,
        order_id=1,
        amount=31.97,
        method=PaymentMethod.CREDIT_CARD,
        status=PaymentStatus.COMPLETED,
        transaction_id="TXN-CC-20260324-001",
        created_at="2026-03-24T11:35:00",
        updated_at="2026-03-24T11:35:30"
    ),
    Payment(
        payment_id=2,
        order_id=2,
        amount=17.98,
        method=PaymentMethod.DIGITAL_WALLET,
        status=PaymentStatus.COMPLETED,
        transaction_id="TXN-DW-20260325-001",
        created_at="2026-03-25T10:20:00",
        updated_at="2026-03-25T10:20:15"
    ),
    Payment(
        payment_id=3,
        order_id=3,
        amount=14.99,
        method=PaymentMethod.CASH,
        status=PaymentStatus.PENDING,
        transaction_id="TXN-CASH-20260325-001",
        created_at="2026-03-25T11:05:00",
        updated_at="2026-03-25T11:05:00"
    ),
]

# Counter for generating unique IDs
payment_id_counter = 4

# Root endpoint
@app.get("/")
def read_root():
    return {
        "service": "Payment Service",
        "status": "running",
        "port": 8004,
        "docs": "/docs"
    }

# GET all payments
@app.get("/payments", response_model=List[Payment])
def get_all_payments(order_id: Optional[int] = None, status: Optional[PaymentStatus] = None):
    """
    Retrieve all payments with optional filtering by order_id and status
    """
    filtered_payments = payments_db

    if order_id is not None:
        filtered_payments = [payment for payment in filtered_payments if payment.order_id == order_id]

    if status is not None:
        filtered_payments = [payment for payment in filtered_payments if payment.status == status]

    return filtered_payments

# GET payment by ID
@app.get("/payments/{payment_id}", response_model=Payment)
def get_payment_by_id(payment_id: int):
    """
    Retrieve a specific payment by its ID
    """
    for payment in payments_db:
        if payment.payment_id == payment_id:
            return payment
    raise HTTPException(status_code=404, detail=f"Payment with ID {payment_id} not found")

# POST create new payment
@app.post("/payments", response_model=Payment, status_code=201)
def create_payment(payment: PaymentCreate):
    """
    Create a new payment record
    """
    global payment_id_counter

    # Validate amount
    if payment.amount <= 0:
        raise HTTPException(status_code=400, detail="Payment amount must be greater than 0")

    # Check if payment for this order already exists
    existing_payment = next((p for p in payments_db if p.order_id == payment.order_id), None)
    if existing_payment:
        raise HTTPException(
            status_code=400,
            detail=f"Payment for order {payment.order_id} already exists with payment_id {existing_payment.payment_id}"
        )

    # Generate transaction ID if not provided
    transaction_id = payment.transaction_id
    if not transaction_id:
        method_prefix = payment.method.value.upper().replace("_", "-")
        timestamp = datetime.now().strftime("%Y%m%d")
        transaction_id = f"TXN-{method_prefix}-{timestamp}-{payment_id_counter:03d}"

    new_payment = Payment(
        payment_id=payment_id_counter,
        order_id=payment.order_id,
        amount=round(payment.amount, 2),
        method=payment.method,
        status=PaymentStatus.PENDING,
        transaction_id=transaction_id,
        created_at=datetime.now().isoformat(),
        updated_at=datetime.now().isoformat()
    )

    payments_db.append(new_payment)
    payment_id_counter += 1

    return new_payment

# PUT update payment
@app.put("/payments/{payment_id}", response_model=Payment)
def update_payment(payment_id: int, payment_update: PaymentUpdate):
    """
    Update an existing payment's information
    """
    for idx, payment in enumerate(payments_db):
        if payment.payment_id == payment_id:
            # Check if payment can be updated
            if payment.status == PaymentStatus.REFUNDED:
                raise HTTPException(
                    status_code=400,
                    detail="Cannot update a refunded payment"
                )

            # Update amount if provided
            if payment_update.amount is not None:
                if payment_update.amount <= 0:
                    raise HTTPException(status_code=400, detail="Payment amount must be greater than 0")
                payment.amount = round(payment_update.amount, 2)

            # Update method if provided
            if payment_update.method is not None:
                payment.method = payment_update.method

            # Update status if provided
            if payment_update.status is not None:
                # Validate status transitions
                if payment.status == PaymentStatus.COMPLETED and payment_update.status == PaymentStatus.PENDING:
                    raise HTTPException(
                        status_code=400,
                        detail="Cannot change status from completed to pending"
                    )
                payment.status = payment_update.status

            # Update transaction ID if provided
            if payment_update.transaction_id is not None:
                payment.transaction_id = payment_update.transaction_id

            payment.updated_at = datetime.now().isoformat()
            payments_db[idx] = payment
            return payment

    raise HTTPException(status_code=404, detail=f"Payment with ID {payment_id} not found")

# DELETE payment
@app.delete("/payments/{payment_id}")
def delete_payment(payment_id: int):
    """
    Delete a payment record from the database
    """
    for idx, payment in enumerate(payments_db):
        if payment.payment_id == payment_id:
            # Only allow deletion if payment is pending or failed
            if payment.status in [PaymentStatus.COMPLETED, PaymentStatus.REFUNDED]:
                raise HTTPException(
                    status_code=400,
                    detail=f"Cannot delete payment with status '{payment.status}'. Consider refunding instead."
                )

            deleted_payment = payments_db.pop(idx)
            return {
                "message": "Payment deleted successfully",
                "deleted_payment": deleted_payment
            }

    raise HTTPException(status_code=404, detail=f"Payment with ID {payment_id} not found")

# PATCH process payment
@app.patch("/payments/{payment_id}/process")
def process_payment(payment_id: int):
    """
    Process a pending payment (simulate payment processing)
    """
    for idx, payment in enumerate(payments_db):
        if payment.payment_id == payment_id:
            if payment.status != PaymentStatus.PENDING:
                raise HTTPException(
                    status_code=400,
                    detail=f"Can only process payments with pending status. Current status: {payment.status}"
                )

            # Simulate payment processing
            payment.status = PaymentStatus.PROCESSING
            payment.updated_at = datetime.now().isoformat()
            payments_db[idx] = payment

            # Immediately complete for demo purposes
            # In real world, this would be async
            payment.status = PaymentStatus.COMPLETED
            payment.updated_at = datetime.now().isoformat()
            payments_db[idx] = payment

            return {
                "message": "Payment processed successfully",
                "payment": payment
            }

    raise HTTPException(status_code=404, detail=f"Payment with ID {payment_id} not found")

# PATCH refund payment
@app.patch("/payments/{payment_id}/refund")
def refund_payment(payment_id: int):
    """
    Refund a completed payment
    """
    for idx, payment in enumerate(payments_db):
        if payment.payment_id == payment_id:
            if payment.status != PaymentStatus.COMPLETED:
                raise HTTPException(
                    status_code=400,
                    detail=f"Can only refund completed payments. Current status: {payment.status}"
                )

            payment.status = PaymentStatus.REFUNDED
            payment.updated_at = datetime.now().isoformat()
            payments_db[idx] = payment

            return {
                "message": "Payment refunded successfully",
                "payment": payment
            }

    raise HTTPException(status_code=404, detail=f"Payment with ID {payment_id} not found")

# Health check endpoint
@app.get("/health")
def health_check():
    total_amount = sum(p.amount for p in payments_db if p.status == PaymentStatus.COMPLETED)

    return {
        "status": "healthy",
        "service": "payment-service",
        "total_payments": len(payments_db),
        "completed_payments": len([p for p in payments_db if p.status == PaymentStatus.COMPLETED]),
        "pending_payments": len([p for p in payments_db if p.status == PaymentStatus.PENDING]),
        "total_revenue": round(total_amount, 2)
    }
