"""
Checkout Service - Handles checkout with payment method options
"""

from typing import Dict, Any, Optional
import re

from app.models.order import Order, OrderStatus, ShippingInfo, PaymentInfo, PaymentMethod, CheckoutMethod
from app.models.cart import Cart
from app.services.cart_service import CartService
from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)

# In-memory order storage
ORDER_STORE: Dict[str, Order] = {}


class CheckoutService:
    """Service for checkout and order processing with payment options"""
    
    def __init__(self):
        self.cart_service = CartService()
    
    def get_order_preview(
        self, 
        session_id: str, 
        email: str, 
        city: str,
        payment_method: PaymentMethod = None
    ) -> Dict[str, Any]:
        """
        Get order preview with totals and optional payment method discount
        """
        cart_summary = self.cart_service.get_cart_summary(session_id)
        
        if cart_summary["is_empty"]:
            return {
                "success": False,
                "message": "No product selected"
            }
        
        subtotal = cart_summary["subtotal"]
        shipping = settings.default_shipping_rate
        
        # Free shipping over threshold
        if subtotal >= settings.free_shipping_threshold:
            shipping = 0.0
        
        # Calculate totals with potential bank transfer discount
        totals = Order.calculate_totals(
            subtotal=subtotal,
            shipping_cost=shipping,
            tax_rate=settings.default_tax_rate,
            payment_method=payment_method,
            bank_discount_rate=settings.bank_transfer_discount
        )
        
        return {
            "success": True,
            "items": cart_summary["items"],
            "subtotal": totals["subtotal"],
            "shipping": totals["shipping_cost"],
            "tax_rate": totals["tax_rate"],
            "tax_amount": totals["tax_amount"],
            "discount_amount": totals["discount_amount"],
            "discount_percentage": totals["discount_percentage"],
            "total": totals["total"],
            "email": email,
            "city": city,
            "payment_method": payment_method.value if payment_method else None,
            "bank_discount_rate": settings.bank_transfer_discount
        }
    
    def get_payment_options_preview(self, session_id: str, email: str, city: str) -> Dict[str, Any]:
        """
        Get preview with both payment options showing the price difference
        """
        cart_summary = self.cart_service.get_cart_summary(session_id)
        
        if cart_summary["is_empty"]:
            return {"success": False, "message": "No product selected"}
        
        subtotal = cart_summary["subtotal"]
        shipping = settings.default_shipping_rate if subtotal < settings.free_shipping_threshold else 0.0
        
        # Calculate for credit card (no discount)
        card_totals = Order.calculate_totals(
            subtotal=subtotal,
            shipping_cost=shipping,
            tax_rate=settings.default_tax_rate,
            payment_method=PaymentMethod.CREDIT_CARD
        )
        
        # Calculate for bank transfer (with discount)
        bank_totals = Order.calculate_totals(
            subtotal=subtotal,
            shipping_cost=shipping,
            tax_rate=settings.default_tax_rate,
            payment_method=PaymentMethod.BANK_TRANSFER,
            bank_discount_rate=settings.bank_transfer_discount
        )
        
        return {
            "success": True,
            "items": cart_summary["items"],
            "subtotal": subtotal,
            "shipping": shipping,
            "email": email,
            "city": city,
            "payment_options": {
                "bank_transfer": {
                    "name": "Bank to Bank Transfer",
                    "description": f"Save {settings.bank_transfer_discount*100:.0f}% with direct bank transfer!",
                    "discount_amount": bank_totals["discount_amount"],
                    "total": bank_totals["total"],
                    "recommended": True
                },
                "credit_card": {
                    "name": "Credit/Debit Card",
                    "description": "Visa, Mastercard, Amex",
                    "discount_amount": 0,
                    "total": card_totals["total"],
                    "recommended": False
                }
            }
        }
    
    def place_order(
        self, 
        session_id: str, 
        email: str, 
        city: str,
        payment_method: PaymentMethod = PaymentMethod.CREDIT_CARD
    ) -> Dict[str, Any]:
        """
        Place order with selected payment method
        """
        logger.info(f"[CHECKOUT] place_order called - session={session_id}, email={email}, city={city}, payment={payment_method.value}")
        
        cart = self.cart_service.get_cart(session_id)
        
        if not cart or cart.is_empty():
            logger.warning(f"[CHECKOUT] Cannot place order - cart is empty for session {session_id}")
            return {
                "success": False,
                "message": "No product selected"
            }
        
        # Create shipping info
        shipping_info = ShippingInfo(email=email, city=city)
        
        # Calculate shipping
        subtotal = cart.subtotal
        shipping_cost = settings.default_shipping_rate if subtotal < settings.free_shipping_threshold else 0.0
        
        # Calculate totals with payment method
        totals = Order.calculate_totals(
            subtotal=subtotal,
            shipping_cost=shipping_cost,
            tax_rate=settings.default_tax_rate,
            payment_method=payment_method,
            bank_discount_rate=settings.bank_transfer_discount
        )
        
        # Create payment info
        payment_info = PaymentInfo(
            method=payment_method,
            discount_applied=totals["discount_amount"],
            discount_percentage=totals["discount_percentage"]
        )
        
        # Create order
        order = Order(
            session_id=session_id,
            items=cart.items.copy(),
            shipping_info=shipping_info,
            payment_info=payment_info,
            subtotal=totals["subtotal"],
            shipping_cost=totals["shipping_cost"],
            tax_rate=totals["tax_rate"],
            tax_amount=totals["tax_amount"],
            discount_amount=totals["discount_amount"],
            total=totals["total"],
            status=OrderStatus.CONFIRMED
        )
        
        # Store order
        ORDER_STORE[order.id] = order
        logger.info(f"Order {order.id} placed with {payment_method.value}")
        
        # Clear cart
        self.cart_service.clear_cart(session_id)
        
        return {
            "success": True,
            "order": self._format_order_confirmation(order),
            "message": "Order placed successfully!"
        }
    
    def _format_order_confirmation(self, order: Order) -> Dict[str, Any]:
        """Format order for confirmation display"""
        return {
            "order_id": order.id,
            "status": order.status.value,
            "items": [
                {
                    "product_name": item.product_name,
                    "quantity": item.quantity,
                    "price": item.price,
                    "subtotal": item.subtotal,
                    "image_url": getattr(item, 'image_url', '')
                }
                for item in order.items
            ],
            "subtotal": order.subtotal,
            "shipping": order.shipping_cost,
            "tax_amount": order.tax_amount,
            "discount_amount": order.discount_amount,
            "total": order.total,
            "payment_method": order.payment_info.method.value if order.payment_info else "credit_card",
            "email": order.shipping_info.email,
            "city": order.shipping_info.city,
            "created_at": order.created_at.isoformat()
        }
    
    def get_order(self, order_id: str) -> Optional[Order]:
        """Get order by ID"""
        return ORDER_STORE.get(order_id)
    
    def parse_shipping_info(self, text: str) -> Dict[str, str]:
        """Parse shipping info from user input"""
        result = {"email": "", "city": ""}
        
        # Extract email
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        email_match = re.search(email_pattern, text)
        if email_match:
            result["email"] = email_match.group()
        
        # Extract city
        remaining = re.sub(email_pattern, '', text)
        remaining = remaining.replace(',', ' ').strip()
        remaining = re.sub(r'\b(city|to|in|at|shipping)\b', '', remaining, flags=re.IGNORECASE)
        remaining = remaining.strip()
        
        if remaining:
            city = remaining.split()[0] if remaining.split() else ""
            result["city"] = city.title()
        
        return result
