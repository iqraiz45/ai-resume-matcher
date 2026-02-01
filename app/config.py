import os
from functools import lru_cache
from pydantic_settings import BaseSettings
from typing import List, Optional

class Settings(BaseSettings):
    # Application Settings
    app_env: str = "development"
    debug: bool = False
    
    # Server Configuration
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    
    # OpenAI Configuration
    openai_api_key: str = ""
    openai_model: str = "gpt-3.5-turbo"
    
    # Security
    secret_key: str = "your-secret-key-here"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # CORS
    allowed_origins: List[str] = ["http://localhost:3000", "http://localhost:8000"]
    
    # File Upload
    max_upload_size: int = 5242880  # 5MB
    allowed_file_types: List[str] = ["application/pdf"]
    
    # Matching Configuration
    min_skill_match_threshold: float = 0.3
    
    model_config = {"extra": "ignore"}

@lru_cache()
def get_settings() -> Settings:
    """Get application settings, cached for performance."""
    return Settings()

# Export settings instance
settings = get_settings()
