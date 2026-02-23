# Product Requirements Document (PRD)

## ShopAssist AI - Universal Checkout Protocol Demo

| Document Info | |
|---------------|---|
| **Product Name** | ShopAssist AI |
| **Version** | 1.0 |
| **Status** | Active Development |
| **Last Updated** | February 2026 |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Problem Statement](#2-problem-statement)
3. [Goals & Objectives](#3-goals--objectives)
4. [Target Users](#4-target-users)
5. [User Stories](#5-user-stories)
6. [Features & Requirements](#6-features--requirements)
7. [User Experience](#7-user-experience)
8. [Technical Requirements](#8-technical-requirements)
9. [Success Metrics](#9-success-metrics)
10. [Risks & Mitigations](#10-risks--mitigations)
11. [Future Roadmap](#11-future-roadmap)
12. [Appendix](#12-appendix)

---

## 1. Executive Summary

### 1.1 Product Vision

ShopAssist AI is an AI-powered conversational shopping assistant that enables users to discover, compare, and purchase products through a natural language chat interface. The application demonstrates the **Universal Checkout Protocol (UCP)** concept—allowing users to complete purchases from any merchant without leaving the conversation.

### 1.2 Value Proposition

| For | Who | ShopAssist AI |
|-----|-----|---------------|
| **Consumers** | Want to find the best deals quickly | Provides AI-curated product recommendations with transparent pricing |
| **Merchants** | Want to reduce cart abandonment | Offers frictionless in-chat checkout |
| **Platforms** | Want to increase conversion rates | Demonstrates innovative UCP technology |

### 1.3 Key Differentiators

- **Conversational Commerce**: Natural language shopping vs. traditional browse-and-click
- **AI Curation**: Intelligent product selection based on price, ratings, and reviews
- **In-Chat Checkout**: Complete purchases without leaving the conversation
- **Payment Flexibility**: Bank transfer discount incentive (2% savings)

---

## 2. Problem Statement

### 2.1 Current State

Online shopping today suffers from several pain points:

| Problem | Impact |
|---------|--------|
| **Information Overload** | Users see hundreds of products, causing decision fatigue |
| **Multi-Tab Syndrome** | Comparing products across sites is tedious |
| **Checkout Friction** | Each merchant requires separate account creation |
| **Price Opacity** | Hidden fees revealed only at checkout |
| **Cart Abandonment** | 70%+ of carts are abandoned due to friction |

### 2.2 Opportunity

Conversational AI can transform shopping by:
- Reducing cognitive load through curated recommendations
- Enabling natural language queries ("Find me headphones under $50")
- Providing unified checkout across merchants
- Offering transparent, all-inclusive pricing upfront

### 2.3 Hypothesis

> If we provide users with an AI assistant that understands their shopping intent, curates the best options, and enables seamless checkout, then we will see higher conversion rates and customer satisfaction compared to traditional e-commerce interfaces.

---

## 3. Goals & Objectives

### 3.1 Business Goals

| Goal | Target | Timeline |
|------|--------|----------|
| Demonstrate UCP viability | Working prototype | MVP |
| Prove conversational commerce UX | Positive user feedback | MVP |
| Showcase payment method incentives | 2% bank transfer adoption | MVP |

### 3.2 Product Objectives

| Objective | Key Result |
|-----------|------------|
| **Simplify Product Discovery** | User finds desired product in < 3 messages |
| **Streamline Checkout** | Complete purchase in < 2 minutes from intent |
| **Increase Transparency** | Show final price including tax/shipping before payment |
| **Reduce Friction** | Zero account creation required |

### 3.3 Success Criteria for MVP

- [ ] User can search for any product via natural language
- [ ] AI returns top 3 relevant products under $100
- [ ] User can select product and proceed to checkout in chat
- [ ] Two payment methods available (bank transfer with discount, credit card)
- [ ] Order confirmation displayed with order ID

---

## 4. Target Users

### 4.1 Primary Persona: "Quick Shopper Quinn"

| Attribute | Description |
|-----------|-------------|
| **Demographics** | 25-45 years old, digitally savvy |
| **Behavior** | Shops online 2-3x per month, values convenience |
| **Pain Points** | Hates browsing multiple sites, wants quick decisions |
| **Goals** | Find good deals fast, complete purchase efficiently |
| **Tech Comfort** | Comfortable with chat interfaces (WhatsApp, iMessage) |

**Quote**: *"I know what I want—just show me the best options and let me buy it."*

### 4.2 Secondary Persona: "Deal Seeker Dana"

| Attribute | Description |
|-----------|-------------|
| **Demographics** | 30-55 years old, budget-conscious |
| **Behavior** | Compares prices across sites before purchasing |
| **Pain Points** | Spends too much time comparing, misses deals |
| **Goals** | Get the best value for money |
| **Tech Comfort** | Moderate; prefers simple interfaces |

**Quote**: *"If I can save a few dollars, I'll take the extra step."*

### 4.3 User Segments

| Segment | % of Users | Key Need |
|---------|------------|----------|
| Convenience Seekers | 50% | Speed and simplicity |
| Deal Hunters | 30% | Best price and discounts |
| Explorers | 20% | Product discovery and comparison |

---

## 5. User Stories

### 5.1 Core User Stories

#### Epic: Product Discovery

| ID | User Story | Acceptance Criteria | Priority |
|----|------------|---------------------|----------|
| US-01 | As a user, I want to describe what I'm looking for in natural language so that I don't need to navigate complex categories | - Accept queries like "I want to buy running shoes"<br>- Extract product type from message<br>- Initiate search automatically | P0 |
| US-02 | As a user, I want to see the top 3 best options so that I can make a quick decision | - Display 3 products max<br>- Show: image, name, price, rating, store<br>- Sort by value (price + rating) | P0 |
| US-03 | As a user, I want to filter by price so that I only see products in my budget | - Default max price: $100<br>- Parse price from query ("under $50") | P1 |

#### Epic: Checkout

| ID | User Story | Acceptance Criteria | Priority |
|----|------------|---------------------|----------|
| US-04 | As a user, I want to buy a product directly in the chat so that I don't leave the conversation | - "Buy Now" button on each product<br>- Checkout flow in chat interface | P0 |
| US-05 | As a user, I want to provide my shipping info easily so that checkout is fast | - Accept format: "email, city"<br>- Auto-parse email and city<br>- Minimal required fields | P0 |
| US-06 | As a user, I want to choose my payment method so that I can use my preferred option | - Show bank transfer and credit card<br>- Display price for each option<br>- Highlight savings for bank transfer | P0 |

#### Epic: Order Management

| ID | User Story | Acceptance Criteria | Priority |
|----|------------|---------------------|----------|
| US-07 | As a user, I want to see order confirmation so that I know my purchase was successful | - Display order ID<br>- Show total paid and any discounts<br>- Confirm email for receipt | P0 |
| US-08 | As a user, I want to start a new search after checkout so that I can continue shopping | - Reset state after order<br>- Keep session active<br>- Clear cart | P1 |

### 5.2 Edge Case Stories

| ID | User Story | Priority |
|----|------------|----------|
| US-09 | As a user, I want to cancel and start over if I change my mind | P1 |
| US-10 | As a user, I want helpful error messages if something goes wrong | P1 |
| US-11 | As a user, I want the AI to ask clarifying questions if my request is unclear | P2 |

---

## 6. Features & Requirements

### 6.1 Functional Requirements

#### FR-1: Conversational Interface

| Requirement | Description | Status |
|-------------|-------------|--------|
| FR-1.1 | Chat-based UI with message bubbles | Implemented |
| FR-1.2 | Real-time typing indicator | Implemented |
| FR-1.3 | Session persistence (in-memory) | Implemented |
| FR-1.4 | Reset/start over command | Implemented |

#### FR-2: Product Search

| Requirement | Description | Status |
|-------------|-------------|--------|
| FR-2.1 | Natural language query parsing | Implemented |
| FR-2.2 | Serper API integration for product search | Implemented |
| FR-2.3 | AI-powered product selection (top 3) | Implemented |
| FR-2.4 | Price filtering (under $100 default) | Implemented |
| FR-2.5 | Product cards with image, name, price, rating | Implemented |

#### FR-3: Shopping Cart

| Requirement | Description | Status |
|-------------|-------------|--------|
| FR-3.1 | Add product to cart | Implemented |
| FR-3.2 | Single product checkout (no multi-item) | Implemented |
| FR-3.3 | Cart summary display | Implemented |

#### FR-4: Checkout Flow

| Requirement | Description | Status |
|-------------|-------------|--------|
| FR-4.1 | Checkout option selection (in-chat vs merchant) | Implemented |
| FR-4.2 | Shipping info collection (email + city) | Implemented |
| FR-4.3 | Payment method selection | Implemented |
| FR-4.4 | Bank transfer discount (2%) | Implemented |
| FR-4.5 | Tax calculation (8%) | Implemented |
| FR-4.6 | Shipping calculation ($5.99, free over $50) | Implemented |

#### FR-5: Order Management

| Requirement | Description | Status |
|-------------|-------------|--------|
| FR-5.1 | Order creation with unique ID | Implemented |
| FR-5.2 | Order confirmation display | Implemented |
| FR-5.3 | Order storage (in-memory) | Implemented |

### 6.2 Non-Functional Requirements

#### NFR-1: Performance

| Requirement | Target |
|-------------|--------|
| NFR-1.1 | API response time | < 3 seconds |
| NFR-1.2 | Product search latency | < 5 seconds |
| NFR-1.3 | UI responsiveness | < 100ms |

#### NFR-2: Scalability

| Requirement | Target |
|-------------|--------|
| NFR-2.1 | Concurrent sessions | 100+ (demo) |
| NFR-2.2 | Session storage | In-memory (demo) |

#### NFR-3: Usability

| Requirement | Target |
|-------------|--------|
| NFR-3.1 | Mobile responsive | Yes |
| NFR-3.2 | Accessibility (basic) | WCAG 2.0 AA |
| NFR-3.3 | Error handling | Graceful with user feedback |

#### NFR-4: Security

| Requirement | Target |
|-------------|--------|
| NFR-4.1 | API key protection | Environment variables |
| NFR-4.2 | Input validation | Pydantic models |
| NFR-4.3 | No real payment processing | Demo only |

---

## 7. User Experience

### 7.1 User Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           SHOPASSIST AI USER FLOW                           │
└─────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────┐
                              │   START     │
                              │   (Open App)│
                              └──────┬──────┘
                                     │
                                     ▼
                              ┌─────────────┐
                              │   WELCOME   │
                              │   Message   │
                              └──────┬──────┘
                                     │
                                     ▼
                              ┌─────────────┐
                              │  USER ASKS  │◄────────────────┐
                              │ "I want..." │                 │
                              └──────┬──────┘                 │
                                     │                        │
                                     ▼                        │
                              ┌─────────────┐                 │
                              │   SEARCH    │                 │
                              │  Products   │                 │
                              └──────┬──────┘                 │
                                     │                        │
                                     ▼                        │
                              ┌─────────────┐                 │
                              │   DISPLAY   │                 │
                              │  Top 3      │                 │
                              └──────┬──────┘                 │
                                     │                        │
                          ┌──────────┼──────────┐             │
                          ▼          ▼          ▼             │
                     ┌────────┐ ┌────────┐ ┌────────┐         │
                     │Product │ │Product │ │Product │         │
                     │   1    │ │   2    │ │   3    │         │
                     └───┬────┘ └───┬────┘ └───┬────┘         │
                         │          │          │              │
                         └──────────┼──────────┘              │
                                    │                         │
                                    ▼                         │
                              ┌─────────────┐                 │
                              │  BUY NOW    │                 │
                              │  (Click)    │                 │
                              └──────┬──────┘                 │
                                     │                        │
                          ┌──────────┴──────────┐             │
                          ▼                     ▼             │
                   ┌─────────────┐       ┌─────────────┐      │
                   │  CHECKOUT   │       │  MERCHANT   │      │
                   │  IN CHAT    │       │    SITE     │──────┘
                   └──────┬──────┘       └─────────────┘
                          │
                          ▼
                   ┌─────────────┐
                   │  SHIPPING   │
                   │    INFO     │
                   │ email, city │
                   └──────┬──────┘
                          │
                          ▼
                   ┌─────────────┐
                   │  PAYMENT    │
                   │  OPTIONS    │
                   └──────┬──────┘
                          │
               ┌──────────┴──────────┐
               ▼                     ▼
        ┌─────────────┐       ┌─────────────┐
        │    BANK     │       │   CREDIT    │
        │  TRANSFER   │       │    CARD     │
        │  (Save 2%)  │       │             │
        └──────┬──────┘       └──────┬──────┘
               │                     │
               └──────────┬──────────┘
                          │
                          ▼
                   ┌─────────────┐
                   │   ORDER     │
                   │ CONFIRMED   │
                   │  (Order ID) │
                   └──────┬──────┘
                          │
                          ▼
                   ┌─────────────┐
                   │   DONE      │
                   │ (Continue?) │
                   └─────────────┘
```

### 7.2 UI Components

| Component | Description | Template |
|-----------|-------------|----------|
| Chat Bubble | User/assistant messages | Styled div |
| Product Card | Image, name, price, rating, Buy button | `product-card-template` |
| Checkout Options | In-chat vs Merchant buttons | `checkout-options-template` |
| Payment Options | Bank/Card with prices | `payment-options-template` |
| Order Confirmation | Order ID, total, savings | `order-confirmation-template` |
| Typing Indicator | Three animated dots | Loading animation |

### 7.3 Interaction Patterns

| Pattern | Trigger | Response |
|---------|---------|----------|
| Natural Language Query | User types product request | AI parses and searches |
| Quick Action | User clicks "Buy Now" | Direct to checkout |
| Form Input | User provides email, city | Parsed and validated |
| Selection | User picks payment method | Order processed |
| Reset | User says "start over" | Session cleared |

---

## 8. Technical Requirements

### 8.1 Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        FRONTEND                                 │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐             │
│  │  index.html │  │   chat.js   │  │  styles.css │             │
│  │  (Jinja2)   │  │ (Vanilla JS)│  │ (Tailwind)  │             │
│  └─────────────┘  └─────────────┘  └─────────────┘             │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FASTAPI BACKEND                            │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                    API Endpoints                         │   │
│  │  /api/v1/chat/*  │  /api/v1/cart/*  │  /api/v1/checkout/*│   │
│  └─────────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                     Services                             │   │
│  │  ChatService │ CartService │ CheckoutService │ SerperSvc │   │
│  └─────────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                      Agents                              │   │
│  │              ShoppingAgent (OpenAI GPT-4)                │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              │
               ┌──────────────┴──────────────┐
               ▼                             ▼
┌─────────────────────────┐   ┌─────────────────────────┐
│       OPENAI API        │   │       SERPER API        │
│   (GPT-4o-mini)         │   │   (Google Shopping)     │
│   - Conversation        │   │   - Product Search      │
│   - Product Selection   │   │   - Price/Rating Data   │
└─────────────────────────┘   └─────────────────────────┘
```

### 8.2 Technology Stack

| Layer | Technology | Purpose |
|-------|------------|---------|
| **Frontend** | HTML/Jinja2, Vanilla JS, Tailwind CSS | UI rendering |
| **Backend** | Python 3.9+, FastAPI, Uvicorn | API server |
| **AI** | OpenAI GPT-4o-mini | Conversation & selection |
| **Search** | Serper API | Product search |
| **Validation** | Pydantic | Data models |
| **Logging** | structlog | Structured logging |

### 8.3 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/v1/chat/session/new` | POST | Create session |
| `/api/v1/chat/message` | POST | Send message |
| `/api/v1/chat/session/{id}` | GET | Get session |
| `/api/v1/chat/session/{id}` | DELETE | Reset session |
| `/api/v1/cart/{id}` | GET | Get cart |
| `/api/v1/cart/{id}/add` | POST | Add to cart |
| `/api/v1/checkout/{id}/place-order` | POST | Place order |
| `/api/v1/products/search` | GET | Search products |

### 8.4 Data Models

```
ChatSession
├── session_id: str
├── messages: List[ChatMessage]
├── current_state: str
└── created_at: datetime

Order
├── id: str
├── session_id: str
├── items: List[CartItem]
├── shipping_info: ShippingInfo
├── payment_info: PaymentInfo
├── subtotal: float
├── tax_amount: float
├── discount_amount: float
├── total: float
└── status: OrderStatus

Product (from Serper)
├── id: str
├── name: str
├── price: float
├── source: str
├── link: str
├── image_url: str
├── rating: float
└── reviews_count: int
```

### 8.5 Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | OpenAI API key |
| `SERPER_API_KEY` | Yes | Serper API key |
| `DEBUG` | No | Enable debug mode |
| `HOST` | No | Server host (default: 0.0.0.0) |
| `PORT` | No | Server port (default: 8000) |

---

## 9. Success Metrics

### 9.1 Key Performance Indicators (KPIs)

| Metric | Definition | Target | Measurement |
|--------|------------|--------|-------------|
| **Task Completion Rate** | % of users who complete a purchase | > 60% | Orders / Sessions |
| **Time to Purchase** | Time from first message to order | < 3 min | Timestamp diff |
| **Search Success Rate** | % of searches returning products | > 90% | Successful / Total |
| **Bank Transfer Adoption** | % choosing bank transfer | > 40% | Bank / Total orders |
| **Session Engagement** | Messages per session | > 5 | Avg messages |

### 9.2 Quality Metrics

| Metric | Target |
|--------|--------|
| API Error Rate | < 1% |
| AI Response Relevance | > 85% (manual review) |
| Page Load Time | < 2 seconds |
| Mobile Usability Score | > 90/100 |

### 9.3 Business Metrics (Future)

| Metric | Description |
|--------|-------------|
| GMV | Gross Merchandise Value |
| Conversion Rate | Visitors to Purchasers |
| Customer Acquisition Cost | Marketing spend / New users |
| Customer Lifetime Value | Revenue per customer over time |

---

## 10. Risks & Mitigations

### 10.1 Technical Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| OpenAI API rate limits | Medium | High | Implement caching, fallback responses |
| Serper API downtime | Low | High | Cache recent searches, show error gracefully |
| AI hallucination | Medium | Medium | Strict JSON response format, validation |
| Session data loss | High | Medium | In-memory only for demo; add persistence for prod |

### 10.2 Product Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Users don't understand chat UX | Medium | High | Clear prompts, example queries |
| Users abandon at payment | Medium | High | Highlight bank discount, simplify flow |
| Products not found | Low | Medium | Expand search, suggest alternatives |
| Incorrect product data | Low | Medium | Validate Serper responses |

### 10.3 Business Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| API costs exceed budget | Medium | Medium | Monitor usage, set limits |
| Legal/compliance issues | Low | High | Demo only, no real payments |
| Competitor replication | High | Low | Focus on UX innovation |

---

## 11. Future Roadmap

### 11.1 Phase 2: Enhanced Features

| Feature | Description | Priority |
|---------|-------------|----------|
| **Multi-item Cart** | Add multiple products before checkout | P1 |
| **User Accounts** | Save preferences, order history | P1 |
| **Real Payment Integration** | Stripe/PayPal integration | P1 |
| **Order Tracking** | Post-purchase status updates | P2 |
| **Product Reviews** | Show detailed reviews | P2 |

### 11.2 Phase 3: Platform Expansion

| Feature | Description | Priority |
|---------|-------------|----------|
| **Mobile App** | Native iOS/Android apps | P1 |
| **Voice Interface** | Voice-based shopping | P2 |
| **Multi-language** | Support for 5+ languages | P2 |
| **Merchant Dashboard** | For merchants to manage products | P2 |

### 11.3 Phase 4: Intelligence

| Feature | Description | Priority |
|---------|-------------|----------|
| **Personalization** | Recommendations based on history | P1 |
| **Price Alerts** | Notify when price drops | P2 |
| **Comparison Engine** | Side-by-side product comparison | P2 |
| **Visual Search** | Upload image to find products | P3 |

---

## 12. Appendix

### 12.1 Glossary

| Term | Definition |
|------|------------|
| **UCP** | Universal Checkout Protocol - standardized checkout across merchants |
| **Conversational Commerce** | Shopping through chat/messaging interfaces |
| **Serper** | Google Search API provider for product data |
| **Session** | A user's conversation context (stateful) |
| **Cart** | Temporary storage for selected products |

### 12.2 References

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Serper API Documentation](https://serper.dev/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Tailwind CSS](https://tailwindcss.com)

### 12.3 Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | ShopAssist Team | Initial PRD |

---

*This PRD is a living document and will be updated as the product evolves.*
