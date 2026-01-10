"""
Fact Checker API
Main Entry Point
"""
import logging
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.routers import api
from config import settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle events."""
    # Startup
    logger.info("Starting Fact Checker API...")
    
    yield
    
    # Shutdown
    logger.info("Shutting down Fact Checker API...")


app = FastAPI(
    title="Fact Checker API",
    description="API for checking facts using Groq LLM",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Configuration
# Allow requests from frontend
origins = [
    "http://localhost:5173",
    "http://localhost:8081",
    "http://localhost:3000",
    "http://127.0.0.1:5173",
    "http://0.0.0.0:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Includes Routers
app.include_router(api.router, prefix="/api", tags=["API"])


@app.get("/")
async def root():
    return {"message": "Fact Checker API is running. Go to /docs for Swagger UI."}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=settings.DEBUG)
