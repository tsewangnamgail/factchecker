"""
Application Configuration
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Base configuration."""
    
    # Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-me')
    
    # Groq API
    GROQ_API_KEY = os.getenv('GROQ_API_KEY', '')
    GROQ_MODEL = os.getenv('GROQ_MODEL', 'llama-3.1-70b-versatile')
    
    # Embedding Model
    EMBEDDING_MODEL = 'all-MiniLM-L6-v2'
    EMBEDDING_DIMENSION = 384
    
    # Chroma
    CHROMA_COLLECTION_NAME = 'fact_check_docs'
    
    # Retrieval Settings
    TOP_K_RESULTS = 10
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    
    # Request Settings
    MAX_URLS = int(os.getenv('MAX_URLS', 10))
    REQUEST_TIMEOUT = int(os.getenv('REQUEST_TIMEOUT', 30))
    USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    
    # Source Credibility Weights
    SOURCE_WEIGHTS = {
        # Wire Services (Highest)
        "reuters": 1.0,
        "associated press": 1.0,
        "ap news": 1.0,
        "afp": 1.0,
        
        # Major International
        "bbc": 0.95,
        "npr": 0.95,
        "pbs": 0.95,
        "the guardian": 0.90,
        "new york times": 0.90,
        "washington post": 0.90,
        "wall street journal": 0.90,
        "al jazeera": 0.88,
        
        # Major National
        "cnn": 0.85,
        "abc news": 0.85,
        "cbs news": 0.85,
        "nbc news": 0.85,
        "fox news": 0.80,
        
        # Regional
        "ndtv": 0.85,
        "times of india": 0.85,
        "hindustan times": 0.85,
        "the hindu": 0.85,
        "indian express": 0.85,
        
        # Digital-First
        "politico": 0.80,
        "axios": 0.80,
        "the hill": 0.80,
        "buzzfeed news": 0.75,
        
        # YouTube (Lower by default)
        "youtube": 0.60,
        
        # Default
        "default": 0.70
    }


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    TESTING = False


class TestingConfig(Config):
    """Testing configuration."""
    DEBUG = True
    TESTING = True


config_by_name = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}