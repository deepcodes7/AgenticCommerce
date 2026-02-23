/**
 * ShopAssist AI - Chat Interface JavaScript
 * Handles product search, checkout, and payment flow
 */

class ShopAssistChat {
    constructor() {
        this.sessionId = null;
        this.isLoading = false;
        this.pendingShippingInfo = null;
        this.selectedProduct = null;
        
        // DOM Elements
        this.chatMessages = document.getElementById('chat-messages');
        this.chatForm = document.getElementById('chat-form');
        this.chatInput = document.getElementById('chat-input');
        this.sendBtn = document.getElementById('send-btn');
        this.resetBtn = document.getElementById('reset-btn');
        
        // Templates
        this.productTemplate = document.getElementById('product-card-template');
        this.checkoutTemplate = document.getElementById('checkout-options-template');
        this.paymentTemplate = document.getElementById('payment-options-template');
        this.confirmationTemplate = document.getElementById('order-confirmation-template');
        
        this.init();
    }
    
    async init() {
        await this.createSession();
        
        this.chatForm.addEventListener('submit', (e) => this.handleSubmit(e));
        this.resetBtn.addEventListener('click', () => this.resetSession());
        
        this.chatInput.focus();
    }
    
    async createSession() {
        try {
            const response = await fetch('/api/v1/chat/session/new', { method: 'POST' });
            const data = await response.json();
            this.sessionId = data.session_id;
            console.log('Session created:', this.sessionId);
        } catch (error) {
            console.error('Failed to create session:', error);
        }
    }
    
    async handleSubmit(e) {
        e.preventDefault();
        
        const message = this.chatInput.value.trim();
        if (!message || this.isLoading) return;
        
        this.chatInput.value = '';
        this.addMessage(message, 'user');
        this.showLoading();
        
        try {
            const response = await fetch('/api/v1/chat/message', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    session_id: this.sessionId,
                    message: message
                })
            });
            
            const data = await response.json();
            this.hideLoading();
            
            if (data.session_id) {
                this.sessionId = data.session_id;
            }
            
            // Add assistant response
            this.addMessage(data.response, 'assistant', data.components);
            
        } catch (error) {
            console.error('Chat error:', error);
            this.hideLoading();
            this.addMessage('Sorry, something went wrong. Please try again.', 'assistant');
        }
    }
    
    addMessage(content, role, components = null) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `flex ${role === 'user' ? 'justify-end' : 'justify-start'}`;
        
        const bubbleClass = role === 'user' 
            ? 'bg-indigo-600 text-white rounded-2xl rounded-br-none' 
            : 'bg-indigo-100 text-gray-800 rounded-2xl rounded-bl-none';
        
        const formattedContent = this.formatContent(content);
        
        messageDiv.innerHTML = `
            <div class="chat-bubble ${role} ${bubbleClass} px-4 py-3 max-w-[80%]">
                <div class="message-content">${formattedContent}</div>
            </div>
        `;
        
        this.chatMessages.appendChild(messageDiv);
        
        // Render components
        if (components) {
            this.renderComponents(components);
        }
        
        this.scrollToBottom();
    }
    
    formatContent(content) {
        return content
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\n/g, '<br>');
    }
    
    renderComponents(components) {
        // Products from Serper search
        if (components.products && components.products.length > 0) {
            this.renderProducts(components.products);
        }
        
        // Checkout options
        if (components.checkout_options || components.show_checkout_options) {
            this.renderCheckoutOptions();
        }
        
        // Shipping form prompt
        if (components.shipping_form) {
            this.showShippingPrompt();
        }
        
        // Payment options
        if (components.payment_options) {
            this.renderPaymentOptions(components.payment_options);
        }
        
        // Order confirmation
        if (components.order_result && components.order_result.success) {
            this.renderOrderConfirmation(components.order_result.order);
        }
        
        // Error handling
        if (components.error) {
            this.addMessage(components.error, 'assistant');
        }
    }
    
    renderProducts(products) {
        const container = document.createElement('div');
        container.className = 'products-grid my-4';
        
        products.forEach(product => {
            const card = this.productTemplate.content.cloneNode(true);
            
            // Set product image
            const img = card.querySelector('.product-image');
            if (product.image_url) {
                img.src = product.image_url;
                img.alt = product.name;
                img.onerror = () => {
                    img.src = 'https://via.placeholder.com/150?text=No+Image';
                };
            } else {
                img.src = 'https://via.placeholder.com/150?text=No+Image';
            }
            
            card.querySelector('.product-name').textContent = product.name;
            card.querySelector('.product-source').textContent = product.source || 'Online Store';
            card.querySelector('.product-price').textContent = `$${product.price.toFixed(2)}`;
            
            // Rating
            const ratingEl = card.querySelector('.product-rating');
            if (product.rating > 0) {
                const stars = '★'.repeat(Math.floor(product.rating)) + '☆'.repeat(5 - Math.floor(product.rating));
                ratingEl.innerHTML = `<span class="star-rating">${stars}</span> <span class="text-gray-500">(${product.reviews_count || 0})</span>`;
            } else {
                ratingEl.textContent = 'No ratings';
            }
            
            // Buy button
            const buyBtn = card.querySelector('.buy-btn');
            buyBtn.addEventListener('click', () => this.selectProduct(product));
            
            container.appendChild(card);
        });
        
        const wrapper = document.createElement('div');
        wrapper.className = 'flex justify-start w-full';
        const innerWrapper = document.createElement('div');
        innerWrapper.className = 'max-w-[95%]';
        innerWrapper.appendChild(container);
        wrapper.appendChild(innerWrapper);
        
        this.chatMessages.appendChild(wrapper);
        this.scrollToBottom();
    }
    
    async selectProduct(product) {
        this.selectedProduct = product;
        
        // Add selection to cart via API
        try {
            const response = await fetch(`/api/v1/cart/${this.sessionId}/add`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    product_id: product.id,
                    quantity: 1
                })
            });
        } catch (e) {
            console.log('Cart update via direct API skipped');
        }
        
        this.addMessage(`Great choice! You selected **${product.name}** for **$${product.price.toFixed(2)}**`, 'assistant');
        this.renderCheckoutOptions();
    }
    
    renderCheckoutOptions() {
        const container = document.createElement('div');
        container.className = 'flex justify-start w-full my-4';
        
        const options = this.checkoutTemplate.content.cloneNode(true);
        
        options.querySelectorAll('.checkout-option').forEach(btn => {
            btn.addEventListener('click', () => {
                const option = btn.dataset.option;
                if (option === 'chat') {
                    this.addMessage("I'll checkout in chat", 'user');
                    this.showShippingPrompt();
                } else {
                    this.addMessage("For this demo, please use 'Checkout in Chat' to see the full payment flow.", 'assistant');
                }
            });
        });
        
        const wrapper = document.createElement('div');
        wrapper.className = 'max-w-[80%]';
        wrapper.appendChild(options);
        container.appendChild(wrapper);
        
        this.chatMessages.appendChild(container);
        this.scrollToBottom();
    }
    
    showShippingPrompt() {
        const hint = document.createElement('div');
        hint.className = 'flex justify-start my-2';
        hint.innerHTML = `
            <div class="bg-indigo-50 border border-indigo-200 text-indigo-700 px-4 py-3 rounded-lg text-sm max-w-[80%]">
                <i class="fas fa-shipping-fast mr-2"></i>
                <strong>Almost there!</strong> Please provide your email and city for shipping.
                <br><span class="text-indigo-500">Example: john@email.com, New York</span>
            </div>
        `;
        this.chatMessages.appendChild(hint);
        this.scrollToBottom();
        this.chatInput.placeholder = "Enter: email, city (e.g., john@email.com, New York)";
    }
    
    renderPaymentOptions(paymentData) {
        if (!paymentData.success) return;
        
        this.pendingShippingInfo = {
            email: paymentData.email,
            city: paymentData.city
        };
        
        const container = document.createElement('div');
        container.className = 'flex justify-start w-full my-4';
        
        const payment = this.paymentTemplate.content.cloneNode(true);
        
        // Fill in product info
        if (this.selectedProduct) {
            const thumb = payment.querySelector('.product-thumb');
            thumb.src = this.selectedProduct.image_url || 'https://via.placeholder.com/64';
            payment.querySelector('.selected-product .product-name').textContent = this.selectedProduct.name;
            payment.querySelector('.selected-product .product-price').textContent = `$${this.selectedProduct.price.toFixed(2)}`;
        } else if (paymentData.items && paymentData.items.length > 0) {
            const item = paymentData.items[0];
            payment.querySelector('.selected-product .product-name').textContent = item.product_name;
            payment.querySelector('.selected-product .product-price').textContent = `$${item.price.toFixed(2)}`;
        }
        
        // Fill in payment totals
        const bankOption = paymentData.payment_options.bank_transfer;
        const cardOption = paymentData.payment_options.credit_card;
        
        payment.querySelector('.bank-total').textContent = `Total: $${bankOption.total.toFixed(2)} (Save $${bankOption.discount_amount.toFixed(2)}!)`;
        payment.querySelector('.card-total').textContent = `Total: $${cardOption.total.toFixed(2)}`;
        
        // Customer info
        payment.querySelector('.customer-email').textContent = paymentData.email;
        payment.querySelector('.customer-city').textContent = paymentData.city;
        
        // Payment option click handlers
        payment.querySelectorAll('.payment-option').forEach(btn => {
            btn.addEventListener('click', () => {
                const method = btn.dataset.method;
                this.processPayment(method);
            });
        });
        
        const wrapper = document.createElement('div');
        wrapper.className = 'max-w-[90%]';
        wrapper.appendChild(payment);
        container.appendChild(wrapper);
        
        this.chatMessages.appendChild(container);
        this.scrollToBottom();
    }
    
    async processPayment(paymentMethod) {
        if (!this.pendingShippingInfo) {
            this.addMessage('Please provide shipping information first.', 'assistant');
            return;
        }
        
        const methodName = paymentMethod === 'bank_transfer' ? 'Bank Transfer' : 'Credit Card';
        this.addMessage(`I'll pay with ${methodName}`, 'user');
        this.showLoading();
        
        try {
            const response = await fetch(`/api/v1/checkout/${this.sessionId}/place-order`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    email: this.pendingShippingInfo.email,
                    city: this.pendingShippingInfo.city,
                    payment_method: paymentMethod
                })
            });
            
            const data = await response.json();
            this.hideLoading();
            
            if (data.success) {
                this.addMessage('Processing your payment...', 'assistant');
                setTimeout(() => {
                    this.renderOrderConfirmation(data.order);
                }, 1000);
            } else {
                this.addMessage(`Sorry, there was an issue: ${data.message || data.detail || 'Please try again.'}`, 'assistant');
            }
        } catch (error) {
            console.error('Payment error:', error);
            this.hideLoading();
            this.addMessage('Sorry, there was an error processing your payment. Please try again.', 'assistant');
        }
    }
    
    renderOrderConfirmation(order) {
        const container = document.createElement('div');
        container.className = 'flex justify-start w-full my-4';
        
        const confirmation = this.confirmationTemplate.content.cloneNode(true);
        
        confirmation.querySelector('.order-id').textContent = order.order_id;
        confirmation.querySelector('.order-total').textContent = `$${order.total.toFixed(2)}`;
        confirmation.querySelector('.confirm-email').textContent = order.email;
        
        // Show discount info if bank transfer was used
        if (order.discount_amount > 0) {
            const discountInfo = confirmation.querySelector('.discount-info');
            discountInfo.querySelector('span').textContent = `You saved $${order.discount_amount.toFixed(2)} with Bank Transfer!`;
            discountInfo.classList.remove('hidden');
        }
        
        // Payment method info
        const methodText = order.payment_method === 'bank_transfer' ? 'Bank to Bank Transfer' : 'Credit Card';
        confirmation.querySelector('.payment-method-info').textContent = `Paid via ${methodText}`;
        
        const wrapper = document.createElement('div');
        wrapper.className = 'max-w-[80%] bg-white border border-green-200 rounded-xl';
        wrapper.appendChild(confirmation);
        container.appendChild(wrapper);
        
        this.chatMessages.appendChild(container);
        this.scrollToBottom();
        
        // Reset state
        this.pendingShippingInfo = null;
        this.selectedProduct = null;
        this.chatInput.placeholder = "Try: 'I want to buy wireless headphones' or 'Find me running shoes'";
    }
    
    showLoading() {
        this.isLoading = true;
        this.sendBtn.disabled = true;
        
        const loadingDiv = document.createElement('div');
        loadingDiv.id = 'loading-indicator';
        loadingDiv.className = 'flex justify-start';
        loadingDiv.innerHTML = `
            <div class="chat-bubble assistant bg-indigo-100 rounded-2xl rounded-bl-none">
                <div class="typing-indicator">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
            </div>
        `;
        this.chatMessages.appendChild(loadingDiv);
        this.scrollToBottom();
    }
    
    hideLoading() {
        this.isLoading = false;
        this.sendBtn.disabled = false;
        
        const loading = document.getElementById('loading-indicator');
        if (loading) loading.remove();
    }
    
    async resetSession() {
        if (this.sessionId) {
            try {
                await fetch(`/api/v1/chat/session/${this.sessionId}`, { method: 'DELETE' });
            } catch (error) {
                console.error('Reset error:', error);
            }
        }
        
        this.chatMessages.innerHTML = '';
        this.pendingShippingInfo = null;
        this.selectedProduct = null;
        this.chatInput.placeholder = "Try: 'I want to buy wireless headphones' or 'Find me running shoes'";
        
        await this.createSession();
        this.addMessage("Welcome to ShopAssist AI! 🛍️ I help you find the best deals on any product. What would you like to buy today?", 'assistant');
    }
    
    scrollToBottom() {
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    window.shopAssist = new ShopAssistChat();
});
