"""Product data models for generic shopping"""

from enum import Enum
from typing import Optional, List
from pydantic import BaseModel, Field


class ProductSource(str, Enum):
    """Product source types"""
    SERPER = "serper"  # From Serper API search
    CATALOG = "catalog"  # From local catalog
    MOCK = "mock"  # Mock/hardcoded data


class Product(BaseModel):
    """Product model - supports both Serper results and local catalog"""
    id: str = Field(..., description="Unique product identifier")
    name: str = Field(..., description="Product name")
    price: float = Field(..., ge=0, description="Product price")
    currency: str = Field(default="USD", description="Currency code")
    source: str = Field(default="Online Store", description="Merchant/source name")
    link: str = Field(default="", description="Product URL")
    image_url: str = Field(default="", description="Product image URL")
    rating: float = Field(default=0, ge=0, le=5, description="Product rating (0-5)")
    reviews_count: int = Field(default=0, ge=0, description="Number of reviews")
    delivery: str = Field(default="Standard shipping", description="Delivery info")
    in_stock: bool = Field(default=True, description="Stock availability")
    description: str = Field(default="", description="Product description")
    product_source: ProductSource = Field(default=ProductSource.SERPER)
    
    @property
    def display_rating(self) -> str:
        """Format rating for display"""
        if self.rating > 0:
            stars = "★" * int(self.rating) + "☆" * (5 - int(self.rating))
            return f"{stars} ({self.reviews_count} reviews)"
        return "No ratings yet"
    
    @property
    def price_display(self) -> str:
        """Format price for display"""
        return f"${self.price:.2f}"
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "serper-1234",
                "name": "Nike Air Max Running Shoes",
                "price": 89.99,
                "currency": "USD",
                "source": "Nike.com",
                "link": "https://nike.com/product/...",
                "image_url": "https://...",
                "rating": 4.5,
                "reviews_count": 1250,
                "delivery": "Free shipping",
                "in_stock": True
            }
        }


class SearchCriteria(BaseModel):
    """Criteria for LLM to select best products"""
    prefer_lowest_price: bool = Field(default=True)
    max_price: float = Field(default=100.0)
    min_rating: float = Field(default=3.5)
    prefer_high_reviews: bool = Field(default=True)
    prefer_free_shipping: bool = Field(default=True)
