"""
Menu Service - FastAPI Microservice
Manages menu items and food catalog for the Online Food Ordering System
Port: 8002
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(
    title="Menu Service",
    description="Manages food menu items and availability",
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
class MenuItem(BaseModel):
    item_id: int
    name: str
    category: str
    price: float
    available: bool
    description: Optional[str] = None
    created_at: Optional[str] = None

class MenuItemCreate(BaseModel):
    name: str
    category: str
    price: float
    available: bool = True
    description: Optional[str] = None

class MenuItemUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    available: Optional[bool] = None
    description: Optional[str] = None

# In-memory database with sample data
menu_db: List[MenuItem] = [
    MenuItem(
        item_id=1,
        name="Margherita Pizza",
        category="Pizza",
        price=12.99,
        available=True,
        description="Classic pizza with tomato sauce, mozzarella, and basil",
        created_at="2026-03-20T10:00:00"
    ),
    MenuItem(
        item_id=2,
        name="Chicken Burger",
        category="Burgers",
        price=9.99,
        available=True,
        description="Grilled chicken breast with lettuce, tomato, and mayo",
        created_at="2026-03-20T10:05:00"
    ),
    MenuItem(
        item_id=3,
        name="Caesar Salad",
        category="Salads",
        price=7.99,
        available=True,
        description="Romaine lettuce, croutons, parmesan, and Caesar dressing",
        created_at="2026-03-20T10:10:00"
    ),
    MenuItem(
        item_id=4,
        name="Pepperoni Pizza",
        category="Pizza",
        price=14.99,
        available=True,
        description="Classic pepperoni pizza with extra cheese",
        created_at="2026-03-20T10:15:00"
    ),
    MenuItem(
        item_id=5,
        name="Chocolate Brownie",
        category="Desserts",
        price=5.99,
        available=True,
        description="Rich chocolate brownie with vanilla ice cream",
        created_at="2026-03-20T10:20:00"
    ),
    MenuItem(
        item_id=6,
        name="Spaghetti Carbonara",
        category="Pasta",
        price=11.99,
        available=False,
        description="Traditional Italian pasta with bacon and cream sauce",
        created_at="2026-03-20T10:25:00"
    ),
]

# Counter for generating unique IDs
menu_item_id_counter = 7

# Root endpoint
@app.get("/")
def read_root():
    return {
        "service": "Menu Service",
        "status": "running",
        "port": 8002,
        "docs": "/docs"
    }

# GET all menu items
@app.get("/menu", response_model=List[MenuItem])
def get_all_menu_items(category: Optional[str] = None, available: Optional[bool] = None):
    """
    Retrieve all menu items with optional filtering by category and availability
    """
    filtered_items = menu_db

    if category:
        filtered_items = [item for item in filtered_items if item.category.lower() == category.lower()]

    if available is not None:
        filtered_items = [item for item in filtered_items if item.available == available]

    return filtered_items

# GET menu item by ID
@app.get("/menu/{item_id}", response_model=MenuItem)
def get_menu_item_by_id(item_id: int):
    """
    Retrieve a specific menu item by its ID
    """
    for item in menu_db:
        if item.item_id == item_id:
            return item
    raise HTTPException(status_code=404, detail=f"Menu item with ID {item_id} not found")

# POST create new menu item
@app.post("/menu", response_model=MenuItem, status_code=201)
def create_menu_item(item: MenuItemCreate):
    """
    Create a new menu item
    """
    global menu_item_id_counter

    # Check if item with same name already exists
    for existing_item in menu_db:
        if existing_item.name.lower() == item.name.lower():
            raise HTTPException(status_code=400, detail="Menu item with this name already exists")

    new_item = MenuItem(
        item_id=menu_item_id_counter,
        name=item.name,
        category=item.category,
        price=item.price,
        available=item.available,
        description=item.description,
        created_at=datetime.now().isoformat()
    )

    menu_db.append(new_item)
    menu_item_id_counter += 1

    return new_item

# PUT update menu item
@app.put("/menu/{item_id}", response_model=MenuItem)
def update_menu_item(item_id: int, item_update: MenuItemUpdate):
    """
    Update an existing menu item's information
    """
    for idx, item in enumerate(menu_db):
        if item.item_id == item_id:
            # Update only provided fields
            if item_update.name is not None:
                # Check if new name already exists for another item
                for other_item in menu_db:
                    if other_item.item_id != item_id and other_item.name.lower() == item_update.name.lower():
                        raise HTTPException(status_code=400, detail="Menu item with this name already exists")
                item.name = item_update.name
            if item_update.category is not None:
                item.category = item_update.category
            if item_update.price is not None:
                if item_update.price < 0:
                    raise HTTPException(status_code=400, detail="Price cannot be negative")
                item.price = item_update.price
            if item_update.available is not None:
                item.available = item_update.available
            if item_update.description is not None:
                item.description = item_update.description

            menu_db[idx] = item
            return item

    raise HTTPException(status_code=404, detail=f"Menu item with ID {item_id} not found")

# DELETE menu item
@app.delete("/menu/{item_id}")
def delete_menu_item(item_id: int):
    """
    Delete a menu item from the database
    """
    for idx, item in enumerate(menu_db):
        if item.item_id == item_id:
            deleted_item = menu_db.pop(idx)
            return {
                "message": "Menu item deleted successfully",
                "deleted_item": deleted_item
            }

    raise HTTPException(status_code=404, detail=f"Menu item with ID {item_id} not found")

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "menu-service",
        "total_items": len(menu_db),
        "available_items": len([item for item in menu_db if item.available])
    }

# Get categories
@app.get("/menu/categories/list")
def get_categories():
    """
    Get all unique categories in the menu
    """
    categories = list(set([item.category for item in menu_db]))
    return {"categories": sorted(categories)}
