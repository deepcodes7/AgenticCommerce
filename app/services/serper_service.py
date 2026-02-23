"""
Serper Service - Product search using Serper API (Google Shopping)
"""

import httpx
from typing import List, Dict, Any, Optional
import json

from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)

SERPER_API_URL = "https://google.serper.dev/shopping"


class SerperService:
    """Service for searching products using Serper API"""
    
    def __init__(self):
        self.api_key = settings.serper_api_key
        self.max_results = settings.max_search_results
        
    async def search_products(self, query: str, max_price: float = None) -> Dict[str, Any]:
        """
        Search for products using Serper Shopping API
        
        Args:
            query: Product search query (e.g., "running shoes", "wireless headphones")
            max_price: Maximum price filter (defaults to settings.max_product_price)
            
        Returns:
            Dict with search results or error
        """
        logger.info(f"[SERPER] Search request: query='{query}', max_price={max_price}")
        
        if not self.api_key:
            logger.warning("[SERPER] API key not configured - search disabled")
            return {
                "success": False,
                "error": "Search service not configured",
                "products": []
            }
        
        max_price = max_price or settings.max_product_price
        
        try:
            headers = {
                "X-API-KEY": self.api_key,
                "Content-Type": "application/json"
            }
            
            payload = {
                "q": query,
                "gl": "us",  # Country
                "hl": "en",  # Language
                "num": self.max_results
            }
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    SERPER_API_URL,
                    headers=headers,
                    json=payload
                )
                response.raise_for_status()
                data = response.json()
            
            # Parse shopping results
            products = self._parse_shopping_results(data, max_price)
            
            logger.info(f"Serper search for '{query}' returned {len(products)} products")
            
            return {
                "success": True,
                "query": query,
                "products": products,
                "total_found": len(products)
            }
            
        except httpx.HTTPStatusError as e:
            logger.error(f"Serper API error: {e.response.status_code}")
            return {
                "success": False,
                "error": f"Search API error: {e.response.status_code}",
                "products": []
            }
        except Exception as e:
            logger.error(f"Serper search error: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "products": []
            }
    
    def _parse_shopping_results(self, data: Dict, max_price: float) -> List[Dict[str, Any]]:
        """Parse Serper shopping results into product list"""
        products = []
        
        shopping_results = data.get("shopping", [])
        
        for item in shopping_results:
            try:
                # Extract price (handle various formats)
                price_str = item.get("price", "0")
                price = self._parse_price(price_str)
                
                # Filter by max price
                if price > max_price:
                    continue
                
                product = {
                    "id": f"serper-{hash(item.get('link', '')) % 10000:04d}",
                    "name": item.get("title", "Unknown Product"),
                    "price": price,
                    "currency": "USD",
                    "source": item.get("source", "Online Store"),
                    "link": item.get("link", ""),
                    "image_url": item.get("imageUrl", ""),
                    "rating": item.get("rating", 0),
                    "reviews_count": item.get("ratingCount", 0),
                    "delivery": item.get("delivery", "Standard shipping"),
                    "in_stock": True
                }
                products.append(product)
                
            except Exception as e:
                logger.warning(f"Error parsing product: {e}")
                continue
        
        return products
    
    def _parse_price(self, price_str: str) -> float:
        """Parse price string to float"""
        if isinstance(price_str, (int, float)):
            return float(price_str)
        
        # Remove currency symbols and clean up
        price_str = str(price_str)
        price_str = price_str.replace("$", "").replace(",", "").strip()
        
        # Handle ranges like "$19.99 - $29.99" - take the lower price
        if "-" in price_str:
            price_str = price_str.split("-")[0].strip()
        
        # Handle "From $X" format
        if "from" in price_str.lower():
            price_str = price_str.lower().replace("from", "").strip()
        
        try:
            return float(price_str)
        except ValueError:
            return 0.0


# Singleton instance
serper_service = SerperService()
