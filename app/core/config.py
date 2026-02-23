"""
Application configuration using Pydantic Settings
"""

from pydantic_settings import BaseSettings
from pydantic import field_validator
from typing import Optional, List, Union


class Settings(BaseSettings):
    """Application settings with environment variable support"""
    
    # Application
    app_name: str = "ShopAssist AI"
    app_version: str = "1.0.0"
    debug: bool = False
    host: str = "0.0.0.0"
    port: int = 8000
    
    # OpenAI Configuration
    openai_api_key: str = ""
    model_name: str = "gpt-4o-mini"
    temperature: float = 0.7
    max_tokens: int = 1500
    
    # Serper API for product search
    serper_api_key: str = ""
    serper_search_type: str = "shopping"  # shopping, search, images
    max_search_results: int = 10
    
    # Shopping Configuration
    default_currency: str = "USD"
    max_product_price: float = 200.00  # Filter products under this price
    num_products_to_show: int = 3  # Number of products to show user
    
    # Payment Configuration
    bank_transfer_discount: float = 0.02  # 2% discount for bank transfer
    
    # Tax Rates
    default_tax_rate: float = 0.08  # 8% default tax
    
    # Shipping
    default_shipping_rate: float = 5.99
    free_shipping_threshold: float = 50.00
    
    # Session Configuration
    session_timeout_minutes: int = 30
    
    # CORS - accepts string or list
    cors_origins: str = "*"
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Get CORS origins as a list"""
        if self.cors_origins == "*":
            return ["*"]
        return [origin.strip() for origin in self.cors_origins.split(",")]
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
        extra = "ignore"  # Ignore extra fields in .env


settings = Settings()
