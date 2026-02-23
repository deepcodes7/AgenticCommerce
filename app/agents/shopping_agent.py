"""
Shopping Agent - AI-powered generic shopping assistant
Searches products via Serper, uses LLM for selection and conversation
"""

from typing import Dict, Any, List, Optional
import json

from openai import AsyncOpenAI

from app.agents.base_agent import BaseAgent, AgentStatus
from app.core.config import settings
from app.core.logging import get_logger
from app.prompts.system_prompts import SHOPPING_ASSISTANT_PROMPT, PRODUCT_SELECTION_PROMPT
from app.models.chat import ChatAction
from app.services.serper_service import serper_service

logger = get_logger(__name__)


class ShoppingAgent(BaseAgent):
    """
    Generic shopping assistant agent that:
    - Searches for any product using Serper API
    - Uses LLM to select best products
    - Guides users through checkout with payment options
    """
    
    def __init__(self, model: str = None):
        super().__init__(
            name="ShopAssist AI",
            capabilities=[
                "search_products",
                "analyze_deals",
                "recommend_products",
                "process_checkout",
                "handle_payments"
            ],
            model=model or settings.model_name
        )
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)
        
    def validate_input(self, input_data: Dict[str, Any]) -> bool:
        """Validate input has required fields"""
        if "message" not in input_data:
            return False
        if not isinstance(input_data["message"], str):
            return False
        if len(input_data["message"].strip()) == 0:
            return False
        return True
    
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process user message and generate response
        """
        if not self.validate_input(input_data):
            logger.warning("[AGENT] Invalid input data received")
            return {
                "response": "I didn't quite understand that. What would you like to buy today?",
                "action": ChatAction.CONTINUE_CHAT,
                "metadata": {}
            }
        
        self.update_status(AgentStatus.BUSY)
        
        try:
            user_message = input_data["message"]
            conversation_history = input_data.get("conversation_history", [])
            cart_info = input_data.get("cart_info", {})
            current_state = input_data.get("current_state", "greeting")
            
            logger.info(f"[AGENT] Processing message: '{user_message[:50]}...'")
            logger.info(f"[AGENT] Current state: {current_state}, Cart empty: {cart_info.get('is_empty', True)}")
            
            # Check for reset command
            if self._is_reset_command(user_message):
                return {
                    "response": "No problem! Let's start fresh. What would you like to shop for today? 🛍️",
                    "action": ChatAction.RESET,
                    "metadata": {}
                }
            
            # Build context for the LLM
            system_message = self._build_system_message(cart_info, current_state)
            
            # Prepare messages for OpenAI
            messages = [{"role": "system", "content": system_message}]
            
            # Add conversation history
            for msg in conversation_history[-6:]:
                messages.append({
                    "role": msg.get("role", "user"),
                    "content": msg.get("content", "")
                })
            
            # Add current user message
            messages.append({"role": "user", "content": user_message})
            
            # Call OpenAI API
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=settings.temperature,
                max_tokens=settings.max_tokens,
                response_format={"type": "json_object"}
            )
            
            assistant_response = response.choices[0].message.content
            
            if response.usage:
                self.add_tokens(response.usage.total_tokens)
            
            # Parse JSON response
            try:
                parsed = json.loads(assistant_response)
                response_text = parsed.get("response", assistant_response)
                action_str = parsed.get("action", "continue_chat")
                metadata = parsed.get("metadata", {})
                
                action = self._map_action(action_str)
                logger.info(f"[AGENT] AI decided: action='{action_str}' -> {action.value}, metadata={metadata}")
                
            except json.JSONDecodeError:
                logger.warning(f"[AGENT] Failed to parse AI response as JSON: {assistant_response[:100]}")
                response_text = assistant_response
                action = ChatAction.CONTINUE_CHAT
                metadata = {}
            
            self.increment_tasks()
            self.update_status(AgentStatus.AVAILABLE)
            
            self.add_to_history("user", user_message)
            self.add_to_history("assistant", response_text)
            
            return {
                "response": response_text,
                "action": action,
                "metadata": metadata
            }
            
        except Exception as e:
            logger.error(f"Shopping agent error: {str(e)}")
            self.update_status(AgentStatus.ERROR)
            return {
                "response": "I apologize, but I'm having trouble processing your request. Please try again.",
                "action": ChatAction.CONTINUE_CHAT,
                "metadata": {"error": str(e)}
            }
    
    async def search_and_select_products(self, query: str) -> Dict[str, Any]:
        """
        Search for products using Serper and use LLM to select best options
        """
        # Search products
        search_results = await serper_service.search_products(
            query=query,
            max_price=settings.max_product_price
        )
        logger.info(f"[AGENT] Search results: {search_results}")
        logger.info(f"[AGENT] Search results products: {search_results['products']}")
        logger.info(f"[AGENT] Search results total found: {search_results['total_found']}")
        
        if not search_results["success"] or not search_results["products"]:
            return {
                "success": False,
                "message": f"I couldn't find any {query} under ${settings.max_product_price:.0f}. Try a different search term?",
                "products": []
            }
        
        products = search_results["products"]
        
        # If we have products, use LLM to select the best ones
        if len(products) > settings.num_products_to_show:
            selected_products = await self._select_best_products(products, query)
        else:
            selected_products = products[:settings.num_products_to_show]
        
        return {
            "success": True,
            "query": query,
            "products": selected_products,
            "total_found": len(products)
        }
    
    async def _select_best_products(self, products: List[Dict], query: str) -> List[Dict]:
        """Use LLM to select the best products from search results"""
        try:
            # Format products for LLM
            products_text = json.dumps([
                {
                    "id": p["id"],
                    "name": p["name"],
                    "price": p["price"],
                    "rating": p.get("rating", 0),
                    "reviews": p.get("reviews_count", 0),
                    "source": p.get("source", ""),
                    "delivery": p.get("delivery", "")
                }
                for p in products
            ], indent=2)
            
            messages = [
                {"role": "system", "content": PRODUCT_SELECTION_PROMPT},
                {"role": "user", "content": f"Select the best 3 products for '{query}' from:\n{products_text}"}
            ]
            
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.3,
                max_tokens=500,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            selected_ids = result.get("selected", result.get("products", []))
            
            # Get the selected products
            if isinstance(selected_ids, list) and selected_ids:
                # Handle both list of IDs and list of objects with id field
                ids_to_find = []
                for item in selected_ids:
                    if isinstance(item, str):
                        ids_to_find.append(item)
                    elif isinstance(item, dict) and "id" in item:
                        ids_to_find.append(item["id"])
                
                selected = [p for p in products if p["id"] in ids_to_find]
                if selected:
                    return selected[:settings.num_products_to_show]
            
            # Fallback: sort by rating and price
            sorted_products = sorted(
                products,
                key=lambda x: (-x.get("rating", 0), x.get("price", 999))
            )
            return sorted_products[:settings.num_products_to_show]
            
        except Exception as e:
            logger.error(f"Product selection error: {e}")
            # Fallback: return first 3 sorted by rating
            sorted_products = sorted(
                products,
                key=lambda x: (-x.get("rating", 0), x.get("price", 999))
            )
            return sorted_products[:settings.num_products_to_show]
    
    def _build_system_message(self, cart_info: Dict, current_state: str) -> str:
        """Build system message with context"""
        context = f"\n\nCurrent State: {current_state}"
        
        if cart_info and cart_info.get("items"):
            cart_summary = f"\n\nSelected Product: {cart_info.get('items', [{}])[0].get('product_name', 'None')}"
            context += cart_summary
        
        return SHOPPING_ASSISTANT_PROMPT + context
    
    def _is_reset_command(self, message: str) -> bool:
        """Check if user wants to reset/start over"""
        reset_phrases = ["start over", "reset", "clear", "begin again", "new search", "cancel", "nevermind"]
        return any(phrase in message.lower() for phrase in reset_phrases)
    
    def _map_action(self, action_str: str) -> ChatAction:
        """Map action string to ChatAction enum"""
        action_map = {
            "search_products": ChatAction.SHOW_PRODUCTS,  # Will trigger search
            "show_products": ChatAction.SHOW_PRODUCTS,
            "select_product": ChatAction.ADD_TO_CART,
            "add_to_cart": ChatAction.ADD_TO_CART,
            "show_cart": ChatAction.SHOW_CART,
            "show_checkout_options": ChatAction.SHOW_CHECKOUT_OPTIONS,
            "collect_shipping_info": ChatAction.COLLECT_SHIPPING_INFO,
            "show_payment_options": ChatAction.SHOW_ORDER_REVIEW,  # Payment options
            "process_payment": ChatAction.PLACE_ORDER,
            "show_order_confirmation": ChatAction.SHOW_ORDER_CONFIRMATION,
            "continue_chat": ChatAction.CONTINUE_CHAT,
            "reset": ChatAction.RESET
        }
        return action_map.get(action_str.lower(), ChatAction.CONTINUE_CHAT)
