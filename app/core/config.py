import os
from typing import Optional
from pydantic import BaseSettings

class Settings(BaseSettings):
    # Application settings
    APP_NAME: str = "Radiology Decision Support System"
    DEBUG: bool = False
    
    # File upload settings
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10 MB
    TEMP_DIR: str = "./temp"
    
    # Ollama settings (no longer used since we're using Hugging Face transformers)
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    MEDGEMMA_MODEL: str = "medgemma"
    
    # Security settings
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-here")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()