"""
Checkout API Endpoints
Handles checkout with payment method options (Bank Transfer vs Card)
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, EmailStr
from typing import Optional

from app.services.checkout_service import CheckoutService
from app.models.order import PaymentMethod
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()

checkout_service = CheckoutService()


class ShippingInfoRequest(BaseModel):
    """Shipping information request"""
    email: EmailStr = Field(..., description="Customer email")
    city: str = Field(..., min_length=2, description="Shipping city")


class PlaceOrderRequest(BaseModel):
    """Place order request with payment method"""
    email: EmailStr = Field(..., description="Customer email")
    city: str = Field(..., min_length=2, description="Shipping city")
    payment_method: str = Field(default="credit_card", description="Payment method: bank_transfer or credit_card")


@router.post("/{session_id}/preview")
async def get_order_preview(session_id: str, request: ShippingInfoRequest):
    """Get order preview with calculated totals"""
    preview = checkout_service.get_order_preview(
        session_id=session_id,
        email=request.email,
        city=request.city
    )
    
    if not preview["success"]:
        raise HTTPException(status_code=400, detail=preview["message"])
    
    return preview


@router.post("/{session_id}/payment-options")
async def get_payment_options(session_id: str, request: ShippingInfoRequest):
    """
    Get payment options with price comparison
    Shows both bank transfer (with 2% discount) and credit card totals
    """
    options = checkout_service.get_payment_options_preview(
        session_id=session_id,
        email=request.email,
        city=request.city
    )
    
    if not options["success"]:
        raise HTTPException(status_code=400, detail=options["message"])
    
    return options


@router.post("/{session_id}/place-order")
async def place_order(session_id: str, request: PlaceOrderRequest):
    """
    Place order with selected payment method
    
    Payment methods:
    - bank_transfer: Get 2% discount with direct bank transfer
    - credit_card: Standard payment with Visa/Mastercard/Amex
    """
    # Map string to enum
    payment_method = PaymentMethod.BANK_TRANSFER if request.payment_method == "bank_transfer" else PaymentMethod.CREDIT_CARD
    
    result = checkout_service.place_order(
        session_id=session_id,
        email=request.email,
        city=request.city,
        payment_method=payment_method
    )
    
    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    
    return result


@router.get("/order/{order_id}")
async def get_order(order_id: str):
    """Get order details by ID"""
    order = checkout_service.get_order(order_id)
    
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    return checkout_service._format_order_confirmation(order)
