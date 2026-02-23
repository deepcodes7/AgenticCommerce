"""
Chat Service - Orchestrates chat interactions with AI agent and Serper search
"""

from typing import Dict, Any, Optional
from datetime import datetime
import uuid

from app.models.chat import ChatMessage, ChatRole, ChatSession, ChatAction
from app.models.cart import CartItem
from app.models.order import PaymentMethod
from app.agents.shopping_agent import ShoppingAgent
from app.services.cart_service import CartService
from app.services.checkout_service import CheckoutService
from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)

def log_step(step: str, details: str = ""):
    """Helper to log flow steps with consistent formatting"""
    logger.info(f"[CHAT FLOW] {step}" + (f" - {details}" if details else ""))

# In-memory storage
SESSION_STORE: Dict[str, ChatSession] = {}
SEARCH_RESULTS_STORE: Dict[str, list] = {}  # Store search results per session
SHIPPING_INFO_STORE: Dict[str, dict] = {}  # Store shipping info per session


class ChatService:
    """
    Orchestrates chat interactions between user and AI shopping agent
    """
    
    def __init__(self):
        self.shopping_agent = ShoppingAgent()
        self.cart_service = CartService()
        self.checkout_service = CheckoutService()
    
    def get_or_create_session(self, session_id: str = None) -> ChatSession:
        """Get existing session or create new one"""
        if not session_id:
            session_id = str(uuid.uuid4())
        
        if session_id not in SESSION_STORE:
            session = ChatSession(session_id=session_id)
            greeting = ChatMessage(
                role=ChatRole.ASSISTANT,
                content="Welcome to ShopAssist AI! 🛍️ I help you find the best deals on any product. What would you like to buy today?",
                action=ChatAction.CONTINUE_CHAT
            )
            session.add_message(greeting)
            SESSION_STORE[session_id] = session
            logger.info(f"Created new chat session: {session_id}")
        
        return SESSION_STORE[session_id]
    
    def get_session(self, session_id: str) -> Optional[ChatSession]:
        """Get session by ID"""
        return SESSION_STORE.get(session_id)
    
    async def process_message(self, session_id: str, user_message: str) -> Dict[str, Any]:
        """
        Process user message and return response with UI components
        """
        log_step("PROCESS MESSAGE START", f"session={session_id}, message='{user_message[:50]}...'")
        
        session = self.get_or_create_session(session_id)
        log_step("SESSION STATE", f"current_state={session.current_state}")
        
        # Add user message to session
        user_msg = ChatMessage(role=ChatRole.USER, content=user_message)
        session.add_message(user_msg)
        
        # Get cart info for context
        cart_summary = self.cart_service.get_cart_summary(session_id)
        log_step("CART STATUS", f"empty={cart_summary['is_empty']}, items={cart_summary.get('item_count', 0)}")
        
        # Check if we have a product in cart and this looks like shipping info
        # This helps the AI recognize the checkout flow even if state is off
        is_potential_shipping_info = self._looks_like_shipping_info(user_message)
        if is_potential_shipping_info and not cart_summary["is_empty"]:
            log_step("DETECTED SHIPPING INFO", "User appears to be providing shipping details")
            # Force the state to help AI recognize checkout flow
            if session.current_state not in ["checkout_options", "collecting_info", "payment_options"]:
                log_step("ADJUSTING STATE", f"Changing from '{session.current_state}' to 'collecting_info'")
                session.current_state = "collecting_info"
        
        # Process through AI agent
        log_step("CALLING AI AGENT", f"state={session.current_state}")
        agent_response = await self.shopping_agent.process({
            "message": user_message,
            "conversation_history": session.get_conversation_history(),
            "cart_info": cart_summary,
            "current_state": session.current_state
        })
        
        response_text = agent_response["response"]
        action = agent_response["action"]
        metadata = agent_response.get("metadata", {})
        
        log_step("AI RESPONSE", f"action={action.value}, metadata={metadata}")
        
        # If cart has items and user provided shipping info, override action to show payment options
        if is_potential_shipping_info and not cart_summary["is_empty"] and action == ChatAction.SHOW_PRODUCTS:
            log_step("ACTION OVERRIDE", "Changing SHOW_PRODUCTS to SHOW_ORDER_REVIEW for checkout flow")
            action = ChatAction.SHOW_ORDER_REVIEW
        
        # Handle action and build response components
        components = await self._handle_action(session_id, action, metadata, user_message)
        
        # Override response if we did a search
        if components.get("search_performed") and components.get("products"):
            response_text = f"I found {len(components['products'])} great options for you! Here are the best deals based on price, ratings, and reviews:"
        
        # Add assistant message
        assistant_msg = ChatMessage(
            role=ChatRole.ASSISTANT,
            content=response_text,
            action=action,
            metadata=metadata
        )
        session.add_message(assistant_msg)
        
        # Update session state
        self._update_session_state(session, action)
        log_step("PROCESS MESSAGE COMPLETE", f"final_state={session.current_state}, action={action.value}")
        
        return {
            "session_id": session_id,
            "response": response_text,
            "action": action.value,
            "components": components,
            "cart_summary": self.cart_service.get_cart_summary(session_id)
        }
    
    def _looks_like_shipping_info(self, message: str) -> bool:
        """Check if message looks like it contains shipping info (email + city)"""
        import re
        has_email = bool(re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', message))
        # Check for common city patterns or comma-separated format
        has_comma = ',' in message
        return has_email and has_comma
    
    async def _handle_action(
        self, 
        session_id: str, 
        action: ChatAction, 
        metadata: Dict[str, Any],
        user_message: str
    ) -> Dict[str, Any]:
        """Handle action and return UI components"""
        log_step("HANDLE ACTION", f"action={action.value}")
        components = {}
        
        if action == ChatAction.SHOW_PRODUCTS:
            # Check if we need to search
            search_query = metadata.get("search_query")
            if search_query:
                log_step("SEARCHING PRODUCTS", f"query='{search_query}'")
                # Perform Serper search and LLM selection
                search_results = await self.shopping_agent.search_and_select_products(search_query)
                
                if search_results["success"]:
                    products = search_results["products"]
                    log_step("SEARCH SUCCESS", f"found {len(products)} products")
                    components["products"] = products
                    components["search_performed"] = True
                    SEARCH_RESULTS_STORE[session_id] = products
                    # IMPORTANT: Store products so cart can find them by ID
                    self.cart_service.store_products(session_id, products)
                else:
                    log_step("SEARCH FAILED", search_results.get("message", "Unknown error"))
                    components["error"] = search_results.get("message", "Search failed")
            elif session_id in SEARCH_RESULTS_STORE:
                log_step("USING CACHED PRODUCTS", f"count={len(SEARCH_RESULTS_STORE[session_id])}")
                # Use existing search results
                components["products"] = SEARCH_RESULTS_STORE[session_id]
                
        elif action == ChatAction.ADD_TO_CART:
            product_id = metadata.get("product_id")
            log_step("ADD TO CART", f"product_id={product_id}")
            if product_id and session_id in SEARCH_RESULTS_STORE:
                # Find the product in search results
                products = SEARCH_RESULTS_STORE[session_id]
                product = next((p for p in products if p["id"] == product_id), None)
                
                if product:
                    log_step("FOUND PRODUCT", f"name='{product.get('name')}'")
                    result = self.cart_service.add_to_cart_from_product(session_id, product)
                    components["cart_action"] = result
                    components["show_checkout_options"] = True
                else:
                    log_step("PRODUCT NOT FOUND", f"product_id={product_id} not in search results")
                    
        elif action == ChatAction.SHOW_CHECKOUT_OPTIONS:
            log_step("SHOW CHECKOUT OPTIONS")
            cart = self.cart_service.get_cart_summary(session_id)
            if not cart["is_empty"]:
                components["checkout_options"] = True
                components["cart"] = cart
            else:
                log_step("CART EMPTY", "Cannot show checkout options")
                
        elif action == ChatAction.COLLECT_SHIPPING_INFO:
            log_step("COLLECT SHIPPING INFO")
            components["shipping_form"] = True
            
        elif action == ChatAction.SHOW_ORDER_REVIEW:
            log_step("SHOW ORDER REVIEW / PAYMENT OPTIONS")
            # This now shows payment options
            email = metadata.get("email", "")
            city = metadata.get("city", "")
            
            if not email or not city:
                parsed = self.checkout_service.parse_shipping_info(user_message)
                email = email or parsed.get("email", "")
                city = city or parsed.get("city", "")
            
            log_step("SHIPPING INFO", f"email={email}, city={city}")
            
            if email and city:
                SHIPPING_INFO_STORE[session_id] = {"email": email, "city": city}
                preview = self.checkout_service.get_payment_options_preview(session_id, email, city)
                log_step("PAYMENT OPTIONS PREVIEW", f"success={preview.get('success')}")
                components["payment_options"] = preview
            else:
                log_step("MISSING SHIPPING INFO", "Showing shipping form")
                components["shipping_form"] = True
                
        elif action == ChatAction.PLACE_ORDER:
            payment_method_str = metadata.get("payment_method", "credit_card")
            payment_method = PaymentMethod.BANK_TRANSFER if payment_method_str == "bank_transfer" else PaymentMethod.CREDIT_CARD
            log_step("PLACE ORDER", f"payment_method={payment_method_str}")
            
            shipping_info = SHIPPING_INFO_STORE.get(session_id, {})
            email = shipping_info.get("email", metadata.get("email", ""))
            city = shipping_info.get("city", metadata.get("city", ""))
            
            if email and city:
                result = self.checkout_service.place_order(session_id, email, city, payment_method)
                log_step("ORDER PLACED", f"success={result.get('success')}")
                components["order_result"] = result
            else:
                log_step("ORDER FAILED", "Missing email or city")
                
        elif action == ChatAction.RESET:
            log_step("RESET SESSION")
            self._reset_session(session_id)
            components["reset"] = True
            
        return components
    
    def _update_session_state(self, session: ChatSession, action: ChatAction) -> None:
        """Update session state based on action"""
        state_map = {
            ChatAction.SHOW_PRODUCTS: "browsing",
            ChatAction.ADD_TO_CART: "product_selected",
            ChatAction.SHOW_CART: "viewing_cart",
            ChatAction.SHOW_CHECKOUT_OPTIONS: "checkout_options",
            ChatAction.COLLECT_SHIPPING_INFO: "collecting_info",
            ChatAction.SHOW_ORDER_REVIEW: "payment_options",
            ChatAction.PLACE_ORDER: "order_placed",
            ChatAction.SHOW_ORDER_CONFIRMATION: "order_confirmed",
            ChatAction.RESET: "greeting",
            ChatAction.CONTINUE_CHAT: session.current_state
        }
        session.current_state = state_map.get(action, session.current_state)
    
    def _reset_session(self, session_id: str) -> None:
        """Reset session"""
        self.cart_service.clear_cart(session_id)
        SEARCH_RESULTS_STORE.pop(session_id, None)
        SHIPPING_INFO_STORE.pop(session_id, None)
        
        if session_id in SESSION_STORE:
            session = SESSION_STORE[session_id]
            session.clear_history()
            greeting = ChatMessage(
                role=ChatRole.ASSISTANT,
                content="Let's start fresh! 🛍️ What would you like to shop for today?",
                action=ChatAction.CONTINUE_CHAT
            )
            session.add_message(greeting)
    
    def select_product(self, session_id: str, product_id: str) -> Dict[str, Any]:
        """Handle product selection from UI (when user clicks Buy Now)"""
        log_step("SELECT PRODUCT FROM UI", f"session={session_id}, product_id={product_id}")
        
        if session_id not in SEARCH_RESULTS_STORE:
            log_step("SELECT FAILED", "No search results found for session")
            return {"success": False, "message": "No search results found"}
        
        products = SEARCH_RESULTS_STORE[session_id]
        product = next((p for p in products if p["id"] == product_id), None)
        
        if not product:
            log_step("SELECT FAILED", f"Product {product_id} not found in search results")
            return {"success": False, "message": "Product not found"}
        
        log_step("PRODUCT FOUND", f"name='{product.get('name')}', price=${product.get('price')}")
        result = self.cart_service.add_to_cart_from_product(session_id, product)
        
        # Update session state to indicate product was selected
        session = self.get_session(session_id)
        if session:
            session.current_state = "product_selected"
            log_step("SESSION STATE UPDATED", "state=product_selected")
        
        return result
    
    def get_conversation_history(self, session_id: str) -> list:
        """Get formatted conversation history"""
        session = self.get_session(session_id)
        if not session:
            return []
        
        return [
            {
                "id": msg.id,
                "role": msg.role.value,
                "content": msg.content,
                "timestamp": msg.timestamp.isoformat(),
                "action": msg.action.value if msg.action else None
            }
            for msg in session.messages
        ]
