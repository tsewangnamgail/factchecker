"""
API Routes
Handles AJAX/Fetch Requests via FastAPI
"""
import logging
import uuid
from typing import Dict, List, Any
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from app.services.pipeline import FactCheckPipeline
from app.utils.helpers import is_valid_url
from app.models.schemas import ValidateUrlRequest, FactCheckRequest, FactCheckResult, SourceInfo
from config import settings

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "message": "Fact-Checker API is running"
    }


@router.post("/validate-url")
async def validate_url(request: ValidateUrlRequest):
    """Validate a single URL."""
    is_valid = is_valid_url(request.url)
    
    return {
        "url": request.url,
        "valid": is_valid
    }


@router.post("/fact-check")
async def fact_check(request: FactCheckRequest):
    """Main fact-checking endpoint."""
    try:
        urls = request.urls
        
        # Validate logic already handled by Pydantic model somewhat, but extra checks here
        max_urls = settings.MAX_URLS
        if len(urls) > max_urls:
            raise HTTPException(status_code=400, detail=f"Maximum {max_urls} URLs allowed")
        
        # Validate each URL
        valid_urls = []
        invalid_urls = []
        
        for url in urls:
            url = url.strip()
            if is_valid_url(url):
                valid_urls.append(url)
            else:
                invalid_urls.append(url)
        
        if not valid_urls:
            return {
                "error": "No valid URLs provided",
                "invalid_urls": invalid_urls
            }
            # Or raise HTTPException(400, ...) depending on desired behavior.
            # Mirroring original flask logic which returned JSON + 400
        
        # Generate session ID
        session_id = str(uuid.uuid4())[:8]
        
        # Process URLs
        logger.info(f"Processing {len(valid_urls)} URLs (session: {session_id})")
        
        # Running pipeline synchronously for now as it's CPU bound/IO bound mixed
        # Ideally this should be run in a threadpool or background task if it takes too long
        pipeline = FactCheckPipeline(session_id=session_id)
        result, source_infos = pipeline.process_urls(valid_urls)
        
        # Prepare response
        return {
            "success": True,
            "session_id": session_id,
            "result": result.model_dump(),  # Pydantic v2
            "sources": [info.model_dump() for info in source_infos],
            "invalid_urls": invalid_urls if invalid_urls else None
        }
    
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    
    except Exception as e:
        logger.error(f"Fact-check error: {e}")
        # In case of API errors, log them
        import traceback
        logger.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail="An error occurred during analysis")


@router.get("/sources")
async def get_source_weights():
    """Get source credibility weights."""
    return {"source_weights": settings.SOURCE_WEIGHTS}
