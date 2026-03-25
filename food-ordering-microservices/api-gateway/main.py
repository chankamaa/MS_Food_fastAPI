"""
API Gateway - FastAPI Reverse Proxy
Central entry point for the Online Food Ordering System
Port: 8000
"""

from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
import httpx
from typing import Optional

app = FastAPI(
    title="Food Ordering API Gateway",
    description="Central API Gateway for Online Food Ordering Microservices",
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

# Service URLs configuration
SERVICES = {
    "order": "http://localhost:8001",
    "menu": "http://localhost:8002",
    "customer": "http://localhost:8003",
    "payment": "http://localhost:8004",
}

# Async HTTP client
http_client = httpx.AsyncClient(timeout=30.0)

# Root endpoint
@app.get("/")
def read_root():
    return {
        "service": "API Gateway",
        "status": "running",
        "port": 8000,
        "version": "1.0.0",
        "services": {
            "orders": f"{SERVICES['order']} -> /api/orders/*",
            "menu": f"{SERVICES['menu']} -> /api/menu/*",
            "customers": f"{SERVICES['customer']} -> /api/customers/*",
            "payments": f"{SERVICES['payment']} -> /api/payments/*"
        },
        "docs": "/docs",
        "service_docs": {
            "order-service": f"{SERVICES['order']}/docs",
            "menu-service": f"{SERVICES['menu']}/docs",
            "customer-service": f"{SERVICES['customer']}/docs",
            "payment-service": f"{SERVICES['payment']}/docs"
        }
    }

# Health check endpoint for gateway
@app.get("/health")
async def health_check():
    """
    Check health of API Gateway and all backend services
    """
    services_health = {}

    for service_name, service_url in SERVICES.items():
        try:
            response = await http_client.get(f"{service_url}/health", timeout=5.0)
            services_health[service_name] = {
                "status": "healthy" if response.status_code == 200 else "unhealthy",
                "response_code": response.status_code,
                "data": response.json() if response.status_code == 200 else None
            }
        except Exception as e:
            services_health[service_name] = {
                "status": "unreachable",
                "error": str(e)
            }

    all_healthy = all(s["status"] == "healthy" for s in services_health.values())

    return {
        "gateway": "healthy",
        "all_services_healthy": all_healthy,
        "services": services_health
    }

# Generic proxy function
async def proxy_request(
    service_url: str,
    path: str,
    request: Request,
    method: str
):
    """
    Generic function to proxy requests to backend services
    """
    # Construct the target URL
    target_url = f"{service_url}{path}"

    # Get request body if present
    body = None
    if method in ["POST", "PUT", "PATCH"]:
        body = await request.body()

    # Get query parameters
    query_params = dict(request.query_params)

    # Get headers (exclude host header)
    headers = dict(request.headers)
    headers.pop("host", None)

    try:
        # Make the proxied request
        response = await http_client.request(
            method=method,
            url=target_url,
            params=query_params,
            content=body,
            headers=headers
        )

        # Return the response
        return JSONResponse(
            content=response.json() if response.text else {},
            status_code=response.status_code,
            headers=dict(response.headers)
        )

    except httpx.ConnectError:
        raise HTTPException(
            status_code=503,
            detail=f"Service unavailable. Could not connect to backend service at {service_url}"
        )
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail=f"Gateway timeout. Backend service at {service_url} took too long to respond"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal gateway error: {str(e)}"
        )

# ============================================================================
# ORDER SERVICE ROUTES - /api/orders/*
# ============================================================================

@app.get("/api/orders")
async def get_all_orders(request: Request):
    """Proxy: Get all orders from order-service"""
    return await proxy_request(SERVICES["order"], "/orders", request, "GET")

@app.get("/api/orders/{order_id}")
async def get_order(order_id: int, request: Request):
    """Proxy: Get specific order by ID"""
    return await proxy_request(SERVICES["order"], f"/orders/{order_id}", request, "GET")

@app.post("/api/orders")
async def create_order(request: Request):
    """Proxy: Create a new order"""
    return await proxy_request(SERVICES["order"], "/orders", request, "POST")

@app.put("/api/orders/{order_id}")
async def update_order(order_id: int, request: Request):
    """Proxy: Update an existing order"""
    return await proxy_request(SERVICES["order"], f"/orders/{order_id}", request, "PUT")

@app.delete("/api/orders/{order_id}")
async def delete_order(order_id: int, request: Request):
    """Proxy: Delete an order"""
    return await proxy_request(SERVICES["order"], f"/orders/{order_id}", request, "DELETE")

@app.patch("/api/orders/{order_id}/cancel")
async def cancel_order(order_id: int, request: Request):
    """Proxy: Cancel an order"""
    return await proxy_request(SERVICES["order"], f"/orders/{order_id}/cancel", request, "PATCH")

# ============================================================================
# MENU SERVICE ROUTES - /api/menu/*
# ============================================================================

@app.get("/api/menu")
async def get_all_menu_items(request: Request):
    """Proxy: Get all menu items"""
    return await proxy_request(SERVICES["menu"], "/menu", request, "GET")

@app.get("/api/menu/{item_id}")
async def get_menu_item(item_id: int, request: Request):
    """Proxy: Get specific menu item by ID"""
    return await proxy_request(SERVICES["menu"], f"/menu/{item_id}", request, "GET")

@app.post("/api/menu")
async def create_menu_item(request: Request):
    """Proxy: Create a new menu item"""
    return await proxy_request(SERVICES["menu"], "/menu", request, "POST")

@app.put("/api/menu/{item_id}")
async def update_menu_item(item_id: int, request: Request):
    """Proxy: Update an existing menu item"""
    return await proxy_request(SERVICES["menu"], f"/menu/{item_id}", request, "PUT")

@app.delete("/api/menu/{item_id}")
async def delete_menu_item(item_id: int, request: Request):
    """Proxy: Delete a menu item"""
    return await proxy_request(SERVICES["menu"], f"/menu/{item_id}", request, "DELETE")

@app.get("/api/menu/categories/list")
async def get_menu_categories(request: Request):
    """Proxy: Get all menu categories"""
    return await proxy_request(SERVICES["menu"], "/menu/categories/list", request, "GET")

# ============================================================================
# CUSTOMER SERVICE ROUTES - /api/customers/*
# ============================================================================

@app.get("/api/customers")
async def get_all_customers(request: Request):
    """Proxy: Get all customers"""
    return await proxy_request(SERVICES["customer"], "/customers", request, "GET")

@app.get("/api/customers/{customer_id}")
async def get_customer(customer_id: int, request: Request):
    """Proxy: Get specific customer by ID"""
    return await proxy_request(SERVICES["customer"], f"/customers/{customer_id}", request, "GET")

@app.post("/api/customers")
async def create_customer(request: Request):
    """Proxy: Create a new customer"""
    return await proxy_request(SERVICES["customer"], "/customers", request, "POST")

@app.put("/api/customers/{customer_id}")
async def update_customer(customer_id: int, request: Request):
    """Proxy: Update an existing customer"""
    return await proxy_request(SERVICES["customer"], f"/customers/{customer_id}", request, "PUT")

@app.delete("/api/customers/{customer_id}")
async def delete_customer(customer_id: int, request: Request):
    """Proxy: Delete a customer"""
    return await proxy_request(SERVICES["customer"], f"/customers/{customer_id}", request, "DELETE")

# ============================================================================
# PAYMENT SERVICE ROUTES - /api/payments/*
# ============================================================================

@app.get("/api/payments")
async def get_all_payments(request: Request):
    """Proxy: Get all payments"""
    return await proxy_request(SERVICES["payment"], "/payments", request, "GET")

@app.get("/api/payments/{payment_id}")
async def get_payment(payment_id: int, request: Request):
    """Proxy: Get specific payment by ID"""
    return await proxy_request(SERVICES["payment"], f"/payments/{payment_id}", request, "GET")

@app.post("/api/payments")
async def create_payment(request: Request):
    """Proxy: Create a new payment"""
    return await proxy_request(SERVICES["payment"], "/payments", request, "POST")

@app.put("/api/payments/{payment_id}")
async def update_payment(payment_id: int, request: Request):
    """Proxy: Update an existing payment"""
    return await proxy_request(SERVICES["payment"], f"/payments/{payment_id}", request, "PUT")

@app.delete("/api/payments/{payment_id}")
async def delete_payment(payment_id: int, request: Request):
    """Proxy: Delete a payment"""
    return await proxy_request(SERVICES["payment"], f"/payments/{payment_id}", request, "DELETE")

@app.patch("/api/payments/{payment_id}/process")
async def process_payment(payment_id: int, request: Request):
    """Proxy: Process a pending payment"""
    return await proxy_request(SERVICES["payment"], f"/payments/{payment_id}/process", request, "PATCH")

@app.patch("/api/payments/{payment_id}/refund")
async def refund_payment(payment_id: int, request: Request):
    """Proxy: Refund a completed payment"""
    return await proxy_request(SERVICES["payment"], f"/payments/{payment_id}/refund", request, "PATCH")

# Cleanup on shutdown
@app.on_event("shutdown")
async def shutdown_event():
    """Close HTTP client on shutdown"""
    await http_client.aclose()
