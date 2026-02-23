"""Order data models with payment method support"""

from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field, computed_field
from datetime import datetime
import uuid

from app.models.cart import CartItem


class OrderStatus(str, Enum):
    """Order status enumeration"""
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class PaymentMethod(str, Enum):
    """Payment method options"""
    BANK_TRANSFER = "bank_transfer"  # Bank to bank - 2% discount
    CREDIT_CARD = "credit_card"  # Visa/Mastercard/Amex


class CheckoutMethod(str, Enum):
    """Checkout method options"""
    IN_CHAT = "in_chat"  # Complete checkout in chat
    MERCHANT_SITE = "merchant_site"  # Redirect to merchant


class ShippingInfo(BaseModel):
    """Shipping information"""
    email: str = Field(..., description="Customer email")
    name: str = Field(default="", description="Customer name")
    address: str = Field(default="123 Main Street", description="Shipping address")
    city: str = Field(..., description="Shipping city")
    state: str = Field(default="", description="State/Province")
    zip_code: str = Field(default="10001", description="ZIP/Postal code")
    country: str = Field(default="USA", description="Country")


class PaymentInfo(BaseModel):
    """Payment information"""
    method: PaymentMethod = Field(..., description="Payment method")
    discount_applied: float = Field(default=0.0, description="Discount amount")
    discount_percentage: float = Field(default=0.0, description="Discount percentage")
    
    # Mock card info (for demo display only)
    card_last_four: str = Field(default="4242", description="Last 4 digits")
    card_brand: str = Field(default="Visa", description="Card brand")


class Order(BaseModel):
    """Order model with payment method support"""
    id: str = Field(default_factory=lambda: f"ORD-{uuid.uuid4().hex[:8].upper()}")
    session_id: str = Field(..., description="Session identifier")
    items: List[CartItem] = Field(..., description="Order items")
    shipping_info: ShippingInfo = Field(..., description="Shipping details")
    payment_info: Optional[PaymentInfo] = Field(None, description="Payment details")
    checkout_method: CheckoutMethod = Field(default=CheckoutMethod.IN_CHAT)
    status: OrderStatus = Field(default=OrderStatus.PENDING)
    
    # Pricing
    subtotal: float = Field(..., ge=0)
    shipping_cost: float = Field(default=5.99, ge=0)
    tax_rate: float = Field(default=0.08)
    tax_amount: float = Field(..., ge=0)
    discount_amount: float = Field(default=0.0, ge=0)
    total: float = Field(..., ge=0)
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    @classmethod
    def calculate_totals(
        cls,
        subtotal: float,
        shipping_cost: float,
        tax_rate: float,
        payment_method: PaymentMethod = None,
        bank_discount_rate: float = 0.02
    ) -> dict:
        """Calculate order totals with optional bank transfer discount"""
        
        # Calculate discount if bank transfer
        discount_amount = 0.0
        discount_percentage = 0.0
        if payment_method == PaymentMethod.BANK_TRANSFER:
            discount_percentage = bank_discount_rate
            discount_amount = round(subtotal * bank_discount_rate, 2)
        
        # Calculate tax on discounted subtotal
        taxable = subtotal - discount_amount + shipping_cost
        tax_amount = round(taxable * tax_rate, 2)
        
        # Calculate total
        total = round(subtotal - discount_amount + shipping_cost + tax_amount, 2)
        
        return {
            "subtotal": subtotal,
            "shipping_cost": shipping_cost,
            "tax_rate": tax_rate,
            "tax_amount": tax_amount,
            "discount_amount": discount_amount,
            "discount_percentage": discount_percentage,
            "total": total
        }
