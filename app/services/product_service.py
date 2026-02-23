"""
Product Service - Now uses Serper API for product search
This is a simplified service since Serper handles the search
"""

from typing import List, Optional, Dict, Any

from app.models.product import Product
from app.services.serper_service import serper_service
from app.core.logging import get_logger
from app.core.config import settings

logger = get_logger(__name__)


class ProductService:
    """
    Service for product operations
    Now primarily wraps Serper search results
    """
    
    def __init__(self):
        self.serper = serper_service
    
    async def search_products(self, query: str, max_price: float = None) -> Dict[str, Any]:
        """
        Search for products using Serper API
        
        Args:
            query: Search query (e.g., "running shoes", "wireless headphones")
            max_price: Maximum price filter
            
        Returns:
            Dict with search results
        """
        max_price = max_price or settings.max_product_price
        return await self.serper.search_products(query, max_price)
    
    def get_product_from_results(self, products: List[Dict], product_id: str) -> Optional[Dict]:
        """Get a specific product from search results by ID"""
        for product in products:
            if product.get("id") == product_id:
                return product
        return None
    
    def format_products_for_display(self, products: List[Dict]) -> str:
        """Format products for text display"""
        if not products:
            return "No products found."
        
        lines = ["Here are the best options I found:\n"]
        for i, p in enumerate(products, 1):
            rating = p.get("rating", 0)
            stars = "★" * int(rating) + "☆" * (5 - int(rating)) if rating > 0 else "No ratings"
            lines.append(f"{i}. **{p.get('name', 'Unknown')}** - ${p.get('price', 0):.2f}")
            lines.append(f"   {stars} ({p.get('reviews_count', 0)} reviews)")
            lines.append(f"   From: {p.get('source', 'Online Store')}\n")
        
        return "\n".join(lines)
