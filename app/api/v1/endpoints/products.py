"""
Products API Endpoints
Now uses Serper for product search
"""

from fastapi import APIRouter, HTTPException
from typing import Optional

from app.services.product_service import ProductService
from app.services.serper_service import serper_service
from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()

product_service = ProductService()


@router.get("/search")
async def search_products(
    query: str,
    max_price: Optional[float] = None
):
    """
    Search for products using Serper API (Google Shopping)
    
    Args:
        query: Search term (e.g., "wireless headphones")
        max_price: Maximum price filter (default: $100)
    """
    max_price = max_price or settings.max_product_price
    
    results = await serper_service.search_products(query, max_price)
    
    if not results["success"]:
        raise HTTPException(status_code=503, detail=results.get("error", "Search failed"))
    
    return results


@router.get("/health")
async def products_health():
    """Check if Serper API is configured"""
    return {
        "serper_configured": bool(settings.serper_api_key),
        "max_product_price": settings.max_product_price,
        "num_products_to_show": settings.num_products_to_show
    }
