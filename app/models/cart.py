"""Cart data models"""

from typing import List, Optional
from pydantic import BaseModel, Field, computed_field
from datetime import datetime


class CartItem(BaseModel):
    """Individual cart item - supports Serper products"""
    product_id: str = Field(..., description="Product ID")
    product_name: str = Field(..., description="Product name")
    price: float = Field(..., ge=0, description="Unit price")
    quantity: int = Field(default=1, ge=1, description="Quantity")
    image_url: str = Field(default="", description="Product image URL")
    source: str = Field(default="", description="Merchant/source")
    link: str = Field(default="", description="Product link")
    rating: float = Field(default=0, description="Product rating")
    
    @computed_field
    @property
    def subtotal(self) -> float:
        """Calculate item subtotal"""
        return round(self.price * self.quantity, 2)


class Cart(BaseModel):
    """Shopping cart"""
    session_id: str = Field(..., description="Session identifier")
    items: List[CartItem] = Field(default_factory=list, description="Cart items")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    @computed_field
    @property
    def item_count(self) -> int:
        """Total number of items in cart"""
        return sum(item.quantity for item in self.items)
    
    @computed_field
    @property
    def subtotal(self) -> float:
        """Cart subtotal before tax and shipping"""
        return round(sum(item.subtotal for item in self.items), 2)
    
    def add_item(self, item: CartItem) -> None:
        """Add item to cart - replace existing for single-item cart"""
        # For this demo, we only keep one item (the selected product)
        self.items = [item]
        self.updated_at = datetime.utcnow()
    
    def remove_item(self, product_id: str) -> bool:
        """Remove item from cart"""
        for i, item in enumerate(self.items):
            if item.product_id == product_id:
                self.items.pop(i)
                self.updated_at = datetime.utcnow()
                return True
        return False
    
    def clear(self) -> None:
        """Clear all items from cart"""
        self.items = []
        self.updated_at = datetime.utcnow()
    
    def is_empty(self) -> bool:
        """Check if cart is empty"""
        return len(self.items) == 0
