"""
API v1 Router
Aggregates all endpoint routers
"""

from fastapi import APIRouter

from app.api.v1.endpoints import chat, products, cart, checkout

api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(
    chat.router,
    prefix="/chat",
    tags=["Chat"]
)

api_router.include_router(
    products.router,
    prefix="/products",
    tags=["Products"]
)

api_router.include_router(
    cart.router,
    prefix="/cart",
    tags=["Cart"]
)

api_router.include_router(
    checkout.router,
    prefix="/checkout",
    tags=["Checkout"]
)
