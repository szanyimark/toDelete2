from fastapi import APIRouter, HTTPException, status
"""
Router module for managing items endpoints.
This module defines API endpoints for retrieving items from an in-memory database.
It provides functionality to fetch all items or retrieve a specific item by its ID.
Endpoints:
    GET /items/ - Retrieve all available items
    GET /items/{id} - Retrieve a specific item by ID
Dependencies:
    - FastAPI APIRouter for endpoint management
    - Item and Item_Response models for data validation
    - HTTPException for error handling
"""
from models.item import Item, Item_Response
from typing import List

router = APIRouter()

# In-memory storage for items

##generate 10 items
items = {i: Item(id=i, name=f"Item {i}", price=10.0 * i, description=f"Description for item {i}") for i in range(1, 11)}


@router.get("/", response_model=List[Item_Response])
def get_all_items():
    """Return a list of all available items."""
    return list(items.values())


@router.get("/{id}", response_model=Item_Response)
def get_item(id: int):
    """Return an item by its ID. Returns 404 if not found."""
    if id not in items:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {id} not found"
        )
    return items[id]
