"""
Cart Service - Handles shopping cart operations for Serper products
"""

from typing import Dict, Optional, Any
from datetime import datetime

from app.models.cart import Cart, CartItem
from app.core.logging import get_logger

logger = get_logger(__name__)

# In-memory cart storage
CART_STORE: Dict[str, Cart] = {}

# Store products from search results so cart can look them up by ID
PRODUCT_STORE: Dict[str, Dict[str, Any]] = {}  # session_id -> {product_id -> product}


class CartService:
    """Service for shopping cart operations"""
    
    def get_or_create_cart(self, session_id: str) -> Cart:
        """Get existing cart or create new one"""
        if session_id not in CART_STORE:
            CART_STORE[session_id] = Cart(session_id=session_id)
            logger.info(f"[CART] Created new cart for session: {session_id}")
        return CART_STORE[session_id]
    
    def get_cart(self, session_id: str) -> Optional[Cart]:
        """Get cart by session ID"""
        return CART_STORE.get(session_id)
    
    def store_products(self, session_id: str, products: list) -> None:
        """Store products from search results so they can be looked up by ID"""
        if session_id not in PRODUCT_STORE:
            PRODUCT_STORE[session_id] = {}
        
        for product in products:
            product_id = product.get("id")
            if product_id:
                PRODUCT_STORE[session_id][product_id] = product
        
        logger.info(f"[CART] Stored {len(products)} products for session {session_id}")
    
    def get_stored_product(self, session_id: str, product_id: str) -> Optional[Dict[str, Any]]:
        """Get a stored product by ID"""
        if session_id in PRODUCT_STORE:
            return PRODUCT_STORE[session_id].get(product_id)
        return None
    
    def add_to_cart(self, session_id: str, product_id: str, quantity: int = 1) -> Dict[str, Any]:
        """
        Add product to cart by ID (looks up from stored products)
        """
        logger.info(f"[CART] add_to_cart called - session: {session_id}, product_id: {product_id}")
        
        # Find the product in stored products
        product = self.get_stored_product(session_id, product_id)
        
        if not product:
            logger.warning(f"[CART] Product {product_id} not found in stored products for session {session_id}")
            # Check if we have any stored products at all
            if session_id in PRODUCT_STORE:
                logger.info(f"[CART] Available product IDs: {list(PRODUCT_STORE[session_id].keys())}")
            return {
                "success": False,
                "message": f"Product {product_id} not found. Please search for products first."
            }
        
        logger.info(f"[CART] Found product: {product.get('name')}")
        return self.add_to_cart_from_product(session_id, product)
    
    def add_to_cart_from_product(self, session_id: str, product: Dict[str, Any]) -> Dict[str, Any]:
        """
        Add a Serper product to cart
        """
        logger.info(f"[CART] add_to_cart_from_product - session: {session_id}, product: {product.get('name')}")
        
        cart = self.get_or_create_cart(session_id)
        
        cart_item = CartItem(
            product_id=product.get("id", "unknown"),
            product_name=product.get("name", "Unknown Product"),
            price=product.get("price", 0),
            quantity=1,
            image_url=product.get("image_url", ""),
            source=product.get("source", ""),
            link=product.get("link", ""),
            rating=product.get("rating", 0)
        )
        
        cart.add_item(cart_item)
        logger.info(f"[CART] Successfully added '{product.get('name')}' (${product.get('price')}) to cart for session {session_id}")
        logger.info(f"[CART] Cart now has {cart.item_count} item(s), subtotal: ${cart.subtotal:.2f}")
        
        return {
            "success": True,
            "message": f"Added {product.get('name')} to your cart!",
            "cart": self.get_cart_summary(session_id)
        }
    
    def remove_from_cart(self, session_id: str, product_id: str) -> Dict[str, Any]:
        """Remove product from cart"""
        cart = self.get_cart(session_id)
        
        if not cart:
            return {"success": False, "message": "Cart not found"}
        
        removed = cart.remove_item(product_id)
        
        if removed:
            return {
                "success": True,
                "message": "Item removed from cart",
                "cart": self.get_cart_summary(session_id)
            }
        return {"success": False, "message": "Item not found in cart"}
    
    def clear_cart(self, session_id: str) -> Dict[str, Any]:
        """Clear all items from cart"""
        cart = self.get_cart(session_id)
        
        if cart:
            cart.clear()
            return {"success": True, "message": "Cart cleared"}
        
        return {"success": False, "message": "Cart not found"}
    
    def get_cart_summary(self, session_id: str) -> Dict[str, Any]:
        """Get cart summary for display"""
        cart = self.get_cart(session_id)
        
        if not cart or cart.is_empty():
            return {
                "items": [],
                "item_count": 0,
                "subtotal": 0.0,
                "is_empty": True
            }
        
        return {
            "items": [
                {
                    "product_id": item.product_id,
                    "product_name": item.product_name,
                    "price": item.price,
                    "quantity": item.quantity,
                    "subtotal": item.subtotal,
                    "image_url": item.image_url,
                    "source": item.source,
                    "link": item.link,
                    "rating": item.rating
                }
                for item in cart.items
            ],
            "item_count": cart.item_count,
            "subtotal": cart.subtotal,
            "is_empty": False
        }
