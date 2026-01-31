from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class Config(BaseSettings):
    """Application configuration loaded from environment variables and .env file."""
    
    # OpenAI Configuration
    OPENAI_API_KEY: Optional[str] = Field(default=None, description="OpenAI API key")
    
    # Database Configuration
    DATABASE_URL: str = Field(
        default="sqlite:///./brainfog.db",
        description="Database connection URL"
    )
    
    # Embedding Model Configuration
    EMBEDDING_MODEL_PATH: Optional[str] = Field(
        default=None,
        description="Path to the embedding model file"
    )
    
    # Application Configuration
    DEBUG: bool = Field(default=False, description="Debug mode")
    LOG_LEVEL: str = Field(default="INFO", description="Logging level")
    
    # API Configuration
    API_PREFIX: str = Field(default="/api", description="API prefix for routes")
    
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True
    )
