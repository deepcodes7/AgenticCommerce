# ShopAssist AI - Complete Shopping Flow Documentation

This document outlines the complete user journey from initial chat to successful order completion.

---

## Part 1: Business Flow (Non-Technical)

### Overview

ShopAssist AI is a conversational shopping assistant that helps users discover products, compare options, and complete purchases through a natural chat interface.

### User Journey

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           SHOPASSIST AI USER JOURNEY                        │
└─────────────────────────────────────────────────────────────────────────────┘

    ┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
    │  START   │────▶│  SEARCH  │────▶│  SELECT  │────▶│ CHECKOUT │────▶│ COMPLETE │
    │  CHAT    │     │ PRODUCTS │     │ PRODUCT  │     │  FLOW    │     │  ORDER   │
    └──────────┘     └──────────┘     └──────────┘     └──────────┘     └──────────┘
         │                │                │                │                │
         ▼                ▼                ▼                ▼                ▼
    "Hi! What      User searches    User clicks     User provides    Order confirmed
     would you     for products     "Buy Now"       shipping &       with order ID
     like to       and sees         on preferred    payment info     and receipt
     buy today?"   top 3 options    product
```

### Step-by-Step Flow

#### Step 1: Welcome & Discovery
| What Happens | User Experience |
|--------------|-----------------|
| User opens the app | Chat interface appears with welcome message |
| AI greets the user | "Welcome to ShopAssist AI! 🛍️ What would you like to buy today?" |
| User can ask for anything | Natural language: "I want to buy wireless headphones" |

#### Step 2: Product Search & Results
| What Happens | User Experience |
|--------------|-----------------|
| AI understands the request | Searches across the internet for matching products |
| Results are curated | AI selects the **top 3 best options** based on: price (under $100), ratings (4+ stars), reviews |
| Products are displayed | Each card shows: image, name, price, rating, store name |
| User can compare | See all options side-by-side in the chat |

#### Step 3: Product Selection
| What Happens | User Experience |
|--------------|-----------------|
| User clicks "Buy Now" | Product is added to cart |
| Checkout options appear | Two choices presented: |
| | **1. Checkout in Chat** (Recommended) - Complete purchase right here |
| | **2. Checkout on Merchant Site** - Go to store's website |

#### Step 4: Shipping Information
| What Happens | User Experience |
|--------------|-----------------|
| User chooses "Checkout in Chat" | Prompt for shipping details appears |
| User provides info | Example: "john@email.com, New York" |
| AI extracts details | Email and city are parsed automatically |

#### Step 5: Payment Selection
| What Happens | User Experience |
|--------------|-----------------|
| Payment options displayed | Two payment methods with clear pricing: |
| **Option A: Bank Transfer** | ✅ **Recommended** - Save 2% on your order! |
| **Option B: Credit Card** | Standard price - Visa, Mastercard, Amex accepted |
| User sees savings | Clear comparison: "$52.99" vs "$54.07" |

#### Step 6: Order Confirmation
| What Happens | User Experience |
|--------------|-----------------|
| User selects payment | "I'll pay with Bank Transfer" |
| Order is processed | Brief processing message shown |
| Confirmation displayed | Order ID, total paid, savings (if bank transfer), email confirmation |
| Ready for next purchase | User can start shopping again |

### Key Features Highlighted

| Feature | Benefit to User |
|---------|-----------------|
| **AI-Powered Search** | No need to browse multiple sites - AI finds the best deals |
| **Curated Results** | Only see top 3 quality options, not hundreds |
| **In-Chat Checkout** | Complete purchase without leaving the conversation |
| **Bank Transfer Discount** | Save 2% by choosing direct bank payment |
| **Natural Language** | Just type like you're talking to a friend |

---

## Part 2: Technical Flow

### Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                              SYSTEM ARCHITECTURE                                    │
└─────────────────────────────────────────────────────────────────────────────────────┘

┌──────────────┐     ┌──────────────────┐     ┌─────────────────────────────────────┐
│   FRONTEND   │     │    FASTAPI       │     │            SERVICES                 │
│              │────▶│    ENDPOINTS     │────▶│                                     │
│  chat.js     │     │                  │     │  ┌─────────────┐  ┌──────────────┐  │
│  index.html  │◀────│  /api/v1/chat    │◀────│  │ ChatService │──│ShoppingAgent │  │
│              │     │  /api/v1/cart    │     │  └─────────────┘  └──────────────┘  │
│              │     │  /api/v1/checkout│     │         │                │          │
└──────────────┘     └──────────────────┘     │         ▼                ▼          │
                                              │  ┌─────────────┐  ┌──────────────┐  │
                                              │  │ CartService │  │SerperService │  │
                                              │  └─────────────┘  └──────────────┘  │
                                              │         │                           │
                                              │         ▼                           │
                                              │  ┌─────────────────┐                │
                                              │  │CheckoutService  │                │
                                              │  └─────────────────┘                │
                                              └─────────────────────────────────────┘
                                                          │
                                              ┌───────────┴───────────┐
                                              ▼                       ▼
                                       ┌─────────────┐         ┌─────────────┐
                                       │  OpenAI    │         │  Serper API │
                                       │  GPT-4     │         │  (Shopping) │
                                       └─────────────┘         └─────────────┘
```

### File Structure

```
app/
├── api/v1/endpoints/
│   ├── chat.py          # Chat message endpoints
│   ├── cart.py          # Cart operations
│   ├── checkout.py      # Payment & order endpoints
│   └── products.py      # Product search endpoint
├── services/
│   ├── chat_service.py      # Orchestrates chat flow
│   ├── cart_service.py      # Cart management
│   ├── checkout_service.py  # Order processing
│   └── serper_service.py    # Product search via Serper API
├── agents/
│   └── shopping_agent.py    # AI agent with OpenAI integration
├── models/
│   ├── chat.py          # ChatSession, ChatMessage, ChatAction
│   ├── cart.py          # Cart, CartItem
│   ├── order.py         # Order, PaymentMethod, PaymentInfo
│   └── product.py       # Product model
├── prompts/
│   └── system_prompts.py    # AI system prompts
└── web/
    ├── templates/
    │   └── index.html       # Main UI template
    └── static/js/
        └── chat.js          # Frontend JavaScript
```

### Detailed Technical Flow

#### Step 1: Session Initialization

```
User opens app
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ FRONTEND: chat.js                                               │
│ ─────────────────                                               │
│ class ShopAssistChat.init()                                     │
│   └── createSession()                                           │
│         └── fetch('/api/v1/chat/session/new', {method: 'POST'}) │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ API: app/api/v1/endpoints/chat.py                               │
│ ─────────────────────────────────                               │
│ @router.post("/session/new")                                    │
│ async def create_session():                                     │
│   └── chat_service.get_or_create_session()                      │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ SERVICE: app/services/chat_service.py                           │
│ ──────────────────────────────────────                          │
│ def get_or_create_session():                                    │
│   ├── session_id = uuid.uuid4()                                 │
│   ├── ChatSession(session_id=session_id)                        │
│   ├── Add greeting message                                      │
│   └── Store in SESSION_STORE                                    │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
Returns: { session_id: "uuid", messages: [...] }
```

#### Step 2: User Sends Message (Product Search)

```
User types: "I want to buy wireless headphones"
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ FRONTEND: chat.js                                               │
│ ─────────────────                                               │
│ handleSubmit(e)                                                 │
│   └── fetch('/api/v1/chat/message', {                           │
│         method: 'POST',                                         │
│         body: { session_id, message }                           │
│       })                                                        │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ API: app/api/v1/endpoints/chat.py                               │
│ ─────────────────────────────────                               │
│ @router.post("/message")                                        │
│ async def send_message(request):                                │
│   └── chat_service.process_message(session_id, message)         │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ SERVICE: app/services/chat_service.py                           │
│ ──────────────────────────────────────                          │
│ async def process_message():                                    │
│   ├── session = get_or_create_session(session_id)               │
│   ├── cart_summary = cart_service.get_cart_summary()            │
│   ├── agent_response = await shopping_agent.process({           │
│   │     message, conversation_history, cart_info, current_state │
│   │   })                                                        │
│   └── components = await _handle_action(action, metadata)       │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ AGENT: app/agents/shopping_agent.py                             │
│ ────────────────────────────────────                            │
│ async def process(input_data):                                  │
│   ├── Build system message with SHOPPING_ASSISTANT_PROMPT       │
│   ├── Call OpenAI API (GPT-4o-mini)                             │
│   │     └── response_format: json_object                        │
│   ├── Parse JSON response                                       │
│   └── Return { response, action, metadata }                     │
│                                                                 │
│ AI Returns:                                                     │
│   {                                                             │
│     "response": "I'll search for wireless headphones...",       │
│     "action": "search_products",                                │
│     "metadata": { "search_query": "wireless headphones" }       │
│   }                                                             │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ SERVICE: app/services/chat_service.py                           │
│ ──────────────────────────────────────                          │
│ async def _handle_action(SHOW_PRODUCTS):                        │
│   ├── search_results = shopping_agent.search_and_select()       │
│   ├── Store products in SEARCH_RESULTS_STORE                    │
│   └── cart_service.store_products() # For cart lookup           │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ AGENT: app/agents/shopping_agent.py                             │
│ ────────────────────────────────────                            │
│ async def search_and_select_products(query):                    │
│   ├── serper_service.search_products(query, max_price=100)      │
│   └── _select_best_products() # LLM selects top 3               │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ SERVICE: app/services/serper_service.py                         │
│ ────────────────────────────────────────                        │
│ async def search_products(query):                               │
│   ├── POST https://google.serper.dev/shopping                   │
│   │     Headers: X-API-KEY                                      │
│   │     Body: { q: query, gl: "us", hl: "en", num: 10 }         │
│   ├── Parse shopping results                                    │
│   └── Filter by max_price, return products                      │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
Returns to frontend: { response, action, components: { products: [...] } }
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ FRONTEND: chat.js                                               │
│ ─────────────────                                               │
│ renderComponents(components)                                    │
│   └── renderProducts(components.products)                       │
│         └── Clone product-card-template for each product        │
│         └── Attach click handler: selectProduct(product)        │
└─────────────────────────────────────────────────────────────────┘
```

#### Step 3: User Clicks "Buy Now"

```
User clicks "Buy Now" button
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ FRONTEND: chat.js                                               │
│ ─────────────────                                               │
│ selectProduct(product)                                          │
│   ├── this.selectedProduct = product                            │
│   ├── fetch(`/api/v1/cart/${sessionId}/add`, {                  │
│   │     method: 'POST',                                         │
│   │     body: { product_id, quantity: 1 }                       │
│   │   })                                                        │
│   ├── addMessage("Great choice! You selected...")               │
│   └── renderCheckoutOptions()                                   │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ API: app/api/v1/endpoints/cart.py                               │
│ ─────────────────────────────────                               │
│ @router.post("/{session_id}/add")                               │
│ async def add_to_cart(session_id, request):                     │
│   └── chat_service.select_product(session_id, product_id)       │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ SERVICE: app/services/chat_service.py                           │
│ ──────────────────────────────────────                          │
│ def select_product(session_id, product_id):                     │
│   ├── Find product in SEARCH_RESULTS_STORE                      │
│   ├── cart_service.add_to_cart_from_product(product)            │
│   └── session.current_state = "product_selected"                │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ SERVICE: app/services/cart_service.py                           │
│ ──────────────────────────────────────                          │
│ def add_to_cart_from_product(session_id, product):              │
│   ├── cart = get_or_create_cart(session_id)                     │
│   ├── CartItem(product_id, name, price, quantity=1, ...)        │
│   └── cart.add_item(cart_item)                                  │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ FRONTEND: chat.js                                               │
│ ─────────────────                                               │
│ renderCheckoutOptions()                                         │
│   └── Clone checkout-options-template                           │
│   └── Display: "Checkout in Chat" | "Checkout on Merchant Site" │
└─────────────────────────────────────────────────────────────────┘
```

#### Step 4: User Provides Shipping Info

```
User clicks "Checkout in Chat"
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ FRONTEND: chat.js                                               │
│ ─────────────────                                               │
│ checkout-option click handler                                   │
│   └── showShippingPrompt()                                      │
│         └── Display: "Please provide your email and city"       │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
User types: "john@email.com, New York"
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ Flow goes through chat message endpoint (same as Step 2)        │
│                                                                 │
│ SERVICE: app/services/chat_service.py                           │
│ ──────────────────────────────────────                          │
│ async def process_message():                                    │
│   ├── _looks_like_shipping_info(message) → True                 │
│   ├── Cart not empty → Adjust state to "collecting_info"        │
│   ├── AI returns action: "show_payment_options"                 │
│   └── _handle_action(SHOW_ORDER_REVIEW)                         │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ SERVICE: app/services/chat_service.py                           │
│ ──────────────────────────────────────                          │
│ _handle_action(SHOW_ORDER_REVIEW):                              │
│   ├── checkout_service.parse_shipping_info(message)             │
│   │     └── Extract email via regex                             │
│   │     └── Extract city from remaining text                    │
│   ├── Store in SHIPPING_INFO_STORE                              │
│   └── checkout_service.get_payment_options_preview()            │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ SERVICE: app/services/checkout_service.py                       │
│ ──────────────────────────────────────────                      │
│ def get_payment_options_preview(session_id, email, city):       │
│   ├── cart_summary = cart_service.get_cart_summary()            │
│   ├── Calculate card_totals (no discount)                       │
│   ├── Calculate bank_totals (2% discount)                       │
│   └── Return payment_options with both prices                   │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
Returns: { components: { payment_options: { bank_transfer: {...}, credit_card: {...} } } }
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ FRONTEND: chat.js                                               │
│ ─────────────────                                               │
│ renderPaymentOptions(paymentData)                               │
│   ├── Clone payment-options-template                            │
│   ├── Fill in product info, totals, savings                     │
│   └── Attach click handlers for payment methods                 │
└─────────────────────────────────────────────────────────────────┘
```

#### Step 5: User Selects Payment & Order Completes

```
User clicks "Bank Transfer" option
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ FRONTEND: chat.js                                               │
│ ─────────────────                                               │
│ processPayment(paymentMethod)                                   │
│   └── fetch(`/api/v1/checkout/${sessionId}/place-order`, {      │
│         method: 'POST',                                         │
│         body: { email, city, payment_method: "bank_transfer" }  │
│       })                                                        │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ API: app/api/v1/endpoints/checkout.py                           │
│ ─────────────────────────────────────                           │
│ @router.post("/{session_id}/place-order")                       │
│ async def place_order(session_id, request):                     │
│   ├── payment_method = PaymentMethod.BANK_TRANSFER              │
│   └── checkout_service.place_order(...)                         │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ SERVICE: app/services/checkout_service.py                       │
│ ──────────────────────────────────────────                      │
│ def place_order(session_id, email, city, payment_method):       │
│   ├── cart = cart_service.get_cart(session_id)                  │
│   ├── ShippingInfo(email=email, city=city)                      │
│   ├── Order.calculate_totals(subtotal, shipping, tax,           │
│   │     payment_method, bank_discount_rate=0.02)                │
│   ├── PaymentInfo(method, discount_applied, discount_percentage)│
│   ├── Order(session_id, items, shipping_info, payment_info,     │
│   │     subtotal, shipping_cost, tax, discount, total,          │
│   │     status=CONFIRMED)                                       │
│   ├── Store in ORDER_STORE                                      │
│   ├── cart_service.clear_cart(session_id)                       │
│   └── Return { success: True, order: {...} }                    │
└─────────────────────────────────────────────────────────────────┘
      │
      ▼
Returns: { success: true, order: { order_id, total, discount_amount, ... } }
      │
      ▼
┌─────────────────────────────────────────────────────────────────┐
│ FRONTEND: chat.js                                               │
│ ─────────────────                                               │
│ renderOrderConfirmation(order)                                  │
│   ├── Clone order-confirmation-template                         │
│   ├── Fill in order_id, total, email                            │
│   ├── Show discount savings (if bank transfer)                  │
│   ├── Reset pendingShippingInfo & selectedProduct               │
│   └── Display confirmation card                                 │
└─────────────────────────────────────────────────────────────────┘
```

### State Machine

```
┌─────────────────────────────────────────────────────────────────┐
│                    SESSION STATE TRANSITIONS                     │
└─────────────────────────────────────────────────────────────────┘

  greeting ──────▶ browsing ──────▶ product_selected
      │               │                    │
      │               │                    ▼
      │               │            checkout_options
      │               │                    │
      │               │                    ▼
      │               │            collecting_info
      │               │                    │
      │               │                    ▼
      │               │            payment_options
      │               │                    │
      │               │                    ▼
      │               │              order_placed
      │               │                    │
      │               │                    ▼
      │               │            order_confirmed
      │               │                    │
      └───────────────┴────────────────────┘
                      │
                   (reset)
```

### ChatAction Enum Mapping

| Action String | ChatAction Enum | Triggers |
|--------------|-----------------|----------|
| `search_products` | `SHOW_PRODUCTS` | Serper search |
| `show_products` | `SHOW_PRODUCTS` | Display cached results |
| `select_product` | `ADD_TO_CART` | Add item to cart |
| `show_checkout_options` | `SHOW_CHECKOUT_OPTIONS` | Display checkout UI |
| `collect_shipping_info` | `COLLECT_SHIPPING_INFO` | Show shipping prompt |
| `show_payment_options` | `SHOW_ORDER_REVIEW` | Display payment methods |
| `process_payment` | `PLACE_ORDER` | Create order |
| `continue_chat` | `CONTINUE_CHAT` | General conversation |
| `reset` | `RESET` | Clear session |

### Data Stores (In-Memory)

| Store | Location | Purpose |
|-------|----------|---------|
| `SESSION_STORE` | chat_service.py | Chat sessions & messages |
| `SEARCH_RESULTS_STORE` | chat_service.py | Products from search |
| `SHIPPING_INFO_STORE` | chat_service.py | Email & city per session |
| `CART_STORE` | cart_service.py | Shopping cart items |
| `PRODUCT_STORE` | cart_service.py | Products indexed by ID |
| `ORDER_STORE` | checkout_service.py | Completed orders |

### External API Calls

| Service | API | Purpose |
|---------|-----|---------|
| **OpenAI** | `chat.completions.create()` | AI conversation & product selection |
| **Serper** | `POST google.serper.dev/shopping` | Product search |

### Key Configuration (app/core/config.py)

| Setting | Default | Description |
|---------|---------|-------------|
| `model_name` | gpt-4o-mini | OpenAI model |
| `max_product_price` | 100.00 | Filter products under this |
| `num_products_to_show` | 3 | Top products to display |
| `bank_transfer_discount` | 0.02 | 2% discount |
| `default_tax_rate` | 0.08 | 8% tax |
| `default_shipping_rate` | 5.99 | Shipping cost |
| `free_shipping_threshold` | 50.00 | Free shipping over |

---

## Logging & Debugging

All flow steps are logged with prefixes:
- `[CHAT FLOW]` - Chat service operations
- `[CART]` - Cart operations
- `[AGENT]` - AI agent decisions
- `[SERPER]` - Product search
- `[CHECKOUT]` - Order processing

Check `logs/app.log` for complete flow traces.
