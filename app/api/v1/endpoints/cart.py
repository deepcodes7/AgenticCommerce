"""
Cart API Endpoints
Handles shopping cart operations
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

from app.services.cart_service import CartService
from app.services.chat_service import ChatService
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()

# Initialize services
cart_service = CartService()
chat_service = ChatService()


class AddToCartRequest(BaseModel):
    """Add to cart request"""
    product_id: str = Field(..., description="Product ID to add")
    quantity: int = Field(default=1, ge=1, description="Quantity to add")


class UpdateQuantityRequest(BaseModel):
    """Update quantity request"""
    quantity: int = Field(..., ge=0, description="New quantity (0 to remove)")


@router.get("/{session_id}")
async def get_cart(session_id: str):
    """
    Get cart contents for a session
    """
    summary = cart_service.get_cart_summary(session_id)
    return summary


@router.post("/{session_id}/add")
async def add_to_cart(session_id: str, request: AddToCartRequest):
    """
    Add product to cart (called when user clicks Buy Now)
    """
    logger.info(f"[CART API] POST /cart/{session_id}/add - product_id={request.product_id}")
    
    # Use chat_service.select_product which properly updates session state
    result = chat_service.select_product(
        session_id=session_id,
        product_id=request.product_id
    )
    
    logger.info(f"[CART API] Result: success={result.get('success')}, message={result.get('message')}")
    
    if not result["success"]:
        # Don't raise error - the UI handles this gracefully
        logger.warning(f"[CART API] Add to cart failed: {result['message']}")
    
    return result


@router.delete("/{session_id}/remove/{product_id}")
async def remove_from_cart(session_id: str, product_id: str):
    """
    Remove product from cart
    """
    result = cart_service.remove_from_cart(session_id, product_id)
    
    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    
    return result


@router.put("/{session_id}/update/{product_id}")
async def update_quantity(session_id: str, product_id: str, request: UpdateQuantityRequest):
    """
    Update product quantity in cart
    """
    result = cart_service.update_quantity(
        session_id=session_id,
        product_id=product_id,
        quantity=request.quantity
    )
    
    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    
    return result


@router.delete("/{session_id}/clear")
async def clear_cart(session_id: str):
    """
    Clear all items from cart
    """
    result = cart_service.clear_cart(session_id)
    
    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    
    return result
