from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import ClassVar

class Settings(BaseSettings):
    PROJECT_NAME: str = "Modern URL Shortener"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str = "sqlite:///./url_shortener.db"
    BASE_URL: str = "http://localhost:8000"
    
    # Configure pydantic to load variables from .env file
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
