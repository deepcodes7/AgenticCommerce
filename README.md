# ShopAssist AI - Universal Checkout Protocol Demo

An AI-powered shopping assistant that helps users find and purchase any product through a conversational interface. This demo showcases the Universal Checkout Protocol (UCP) with emphasis on payment method options.

## Key Features

- **AI Product Search** - Uses Serper API (Google Shopping) to find real products
- **Smart Selection** - LLM analyzes results and recommends best options (price, ratings, reviews)
- **Conversational Checkout** - Complete purchases through natural chat
- **Payment Options** - Bank-to-bank transfer (2% discount) vs Credit Card
- **UCP Flow Demo** - Demonstrates universal checkout across merchants

## Demo Flow

```
1. User: "I want to buy wireless headphones"
         ↓
2. AI searches Serper → Gets real products
         ↓
3. LLM selects top 3 (price < $, high ratings)
         ↓
4. User clicks "Buy Now" on preferred product
         ↓
5. Checkout Options:
   - [Checkout in Chat] ← Recommended
   - [Checkout on Merchant Site]
         ↓
6. User provides: email, city
         ↓
7. Payment Options:
   ┌─────────────────────────────────┐
   │ 🏦 Bank to Bank Transfer        │
   │    Save 2%! Total: $XX.XX       │ ← Recommended
   └─────────────────────────────────┘
   ┌─────────────────────────────────┐
   │ 💳 Credit/Debit Card            │
   │    Visa, MC, Amex: $XX.XX       │
   └─────────────────────────────────┘
         ↓
8. Order Confirmation with savings shown
```

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Chat Interface (UI)                      │
│        Modern responsive design with Tailwind CSS           │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│                   FastAPI Backend                           │
│         /api/v1/chat, /products, /cart, /checkout           │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│                  Service Layer                              │
│   ChatService → CartService → CheckoutService               │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│                 Shopping Agent                              │
│         OpenAI GPT-4o-mini for conversation                 │
│         Serper API for product search                       │
│         LLM selection for best products                     │
└─────────────────────────────────────────────────────────────┘
```

## Tech Stack

- **Backend**: Python 3.9+, FastAPI, Pydantic
- **AI**: OpenAI GPT-4o-mini
- **Search**: Serper API (Google Shopping)
- **Frontend**: Jinja2, Tailwind CSS, Vanilla JS
- **Server**: Uvicorn ASGI

## Quick Start

### Prerequisites

- Python 3.9+
- OpenAI API key
- Serper API key (get one at https://serper.dev)

### Installation

```bash
# Navigate to project
cd "Agentic Commerce"

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements/base.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys

# Run the app
uvicorn app.main:app --reload
```

Open http://localhost:8000

### Try These Searches

- "I want to buy wireless headphones"
- "Find me running shoes under $80"
- "I need a laptop stand"
- "Buy me a coffee maker"

## Project Structure

```
Agentic Commerce/
├── app/
│   ├── agents/
│   │   ├── base_agent.py         # Base agent class
│   │   └── shopping_agent.py     # AI shopping assistant
│   ├── api/v1/endpoints/
│   │   ├── chat.py               # Chat endpoints
│   │   ├── products.py           # Product endpoints
│   │   ├── cart.py               # Cart endpoints
│   │   └── checkout.py           # Checkout with payment options
│   ├── core/
│   │   ├── config.py             # Settings
│   │   └── logging.py            # Logging
│   ├── models/
│   │   ├── product.py            # Product model (Serper)
│   │   ├── cart.py               # Cart model
│   │   ├── order.py              # Order with payment methods
│   │   └── chat.py               # Chat models
│   ├── prompts/
│   │   └── system_prompts.py     # AI prompts
│   ├── services/
│   │   ├── serper_service.py     # Product search
│   │   ├── chat_service.py       # Chat orchestration
│   │   ├── cart_service.py       # Cart management
│   │   └── checkout_service.py   # Checkout & payments
│   ├── web/
│   │   ├── templates/            # HTML templates
│   │   └── static/               # CSS, JS
│   └── main.py
├── requirements/base.txt
├── .env.example
└── README.md
```

## Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key | Required |
| `SERPER_API_KEY` | Serper API key for search | Required |
| `MODEL_NAME` | LLM model | gpt-4o-mini |
| `MAX_PRODUCT_PRICE` | Price filter | 100.00 |
| `NUM_PRODUCTS_TO_SHOW` | Products shown | 3 |
| `BANK_TRANSFER_DISCOUNT` | Bank discount | 0.02 (2%) |

## API Endpoints

### Chat
- `POST /api/v1/chat/message` - Send message
- `POST /api/v1/chat/session/new` - Create session
- `DELETE /api/v1/chat/session/{id}` - Reset session

### Checkout
- `POST /api/v1/checkout/{session}/payment-options` - Get payment options
- `POST /api/v1/checkout/{session}/place-order` - Place order

## Payment Methods

### Bank to Bank Transfer (Recommended)
- 2% discount on subtotal
- Simulates direct bank payment
- Demonstrates UCP value proposition

### Credit/Debit Card
- Standard payment
- Visa, Mastercard, Amex
- No discount applied

## Disclaimer

**This is a DEMO application.**

- No real payments processed
- Products from Serper are real listings but purchases are simulated
- All payment flows are mocked
- Not for production use

## License

MIT

---

**Built to demonstrate AI-powered Universal Checkout Protocol (UCP)**
