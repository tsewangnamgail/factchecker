"""
Configuration settings
"""
import os
from typing import List, Dict
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # App
    DEBUG: bool = True
    SECRET_KEY: str = "dev-secret-key-change-me"
    
    # API Limits
    MAX_URLS: int = 10
    REQUEST_TIMEOUT: int = 30
    
    # Groq API
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "llama-3.1-8b-instant"
    
    # Embedding Model
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    EMBEDDING_DIMENSION: int = 384
    
    # Retrieval Settings
    TOP_K_RESULTS: int = 10
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    
    # Source Credibility Weights
    SOURCE_WEIGHTS: Dict[str, float] = {
        "reuters": 1.0, "associated press": 1.0, "ap news": 1.0, "afp": 1.0,
        "bbc": 0.95, "npr": 0.95, "pbs": 0.95, "the guardian": 0.90,
        "new york times": 0.90, "washington post": 0.90, "wall street journal": 0.90,
        "cnn": 0.85, "abc news": 0.85, "cbs news": 0.85, "nbc news": 0.85,
        "fox news": 0.80, "youtube": 0.60, "default": 0.70
    }
    
    USER_AGENT: str = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'

    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"

settings = Settings()
