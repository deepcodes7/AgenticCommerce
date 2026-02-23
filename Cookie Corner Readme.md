# Cookie Corner - UCP Shopping Chat Demo

An interactive chatbot-style e-commerce demo that showcases a simplified Universal Checkout Protocol (UCP) flow. Users can browse products, add to cart, and complete checkout - all within a conversational chat interface.

## What It Does

This demo simulates a complete shopping experience through chat:

1. **Browse Products** - User expresses intent to buy cookies
2. **View Catalog** - See product cards with images, prices, and stock status
3. **Add to Cart** - Click "Add to Cart" on desired items
4. **Choose Checkout** - Select between website checkout or in-chat checkout
5. **Provide Info** - Enter email and shipping city (e.g., "Toronto")
6. **Review Order** - See itemized summary with tax and shipping calculated
7. **Place Order** - Confirm and receive order confirmation

## Features

- **Conversational Shopping** - Natural chat interface for browsing and buying
- **Product Cards** - Visual product display with emoji icons, prices, and stock info
- **Smart Checkout** - Choose between website redirect or in-chat completion
- **Dynamic Pricing** - Tax calculated based on shipping location (13% HST for Toronto, 5% GST elsewhere in Canada)
- **Order Confirmation** - Beautiful confirmation with order ID and details

## Getting Started

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build
```

The app will be available at `http://localhost:5173`

## Demo Script

### Complete Flow Walkthrough

1. **Start** - The assistant greets you
2. **Type**: `I want to buy cookies today`
3. **See**: Two cookie products displayed with prices and "Add to Cart" buttons
4. **Click**: "Add to Cart" on "Classic Chocolate Chip Cookies" ($12.99)
5. **Click**: "Proceed to Checkout"
6. **See**: Two checkout options - website or in-chat
7. **Click**: "Checkout in Chat" (recommended)
8. **Type**: `john@email.com, Toronto`
9. **See**: Order review with:
   - Subtotal: $12.99
   - Shipping: $7.99 (Canada)
   - Tax (13% HST): $2.73
   - Total: $23.71
10. **Click**: "Place Order - $23.71"
11. **See**: Order confirmation with order ID

### Alternative Inputs

- Type any shopping intent: "buy", "cookies", "shop", "what do you have"
- Provide email and city separately or together
- Try different cities: "Vancouver", "New York", "Montreal"
- Type `start over` to reset

## Tech Stack

- **Vite** - Build tool and dev server
- **React 19** - UI framework
- **TypeScript** - Type safety
- **CSS** - Custom warm cookie-themed styling

## Project Structure

```
src/
├── components/
│   ├── Chat.tsx              # Main chat container
│   ├── ChatInput.tsx         # Message input field
│   ├── ChatMessage.tsx       # Message bubble with embedded components
│   ├── CheckoutOptions.tsx   # Website vs Chat checkout choice
│   ├── OrderConfirmation.tsx # Order success display
│   ├── OrderReview.tsx       # Order summary with totals
│   ├── ProductCard.tsx       # Product display card
│   └── QuickReplies.tsx      # Quick reply buttons
├── data/
│   └── products.ts           # Cookie catalog and order logic
├── hooks/
│   └── useShoppingChat.ts    # Main state machine and chat logic
├── types/
│   └── index.ts              # TypeScript type definitions
├── App.tsx
├── App.css
└── main.tsx
```

## Disclaimer

**This is a DEMO ONLY application.**

- No real products or payments
- No actual network requests
- No data persistence
- All prices and taxes are simulated
- Not intended for production use

This demo illustrates how UCP enables conversational commerce experiences.

## License

MIT
