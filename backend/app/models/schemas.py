"""
Data Models
"""
from typing import List, Optional, Any, Dict
from pydantic import BaseModel, Field, field_validator
import hashlib

class Document(BaseModel):
    """Represents a processed document with metadata."""
    content: str
    source_type: str  # "news" or "youtube"
    source_name: str
    url: str
    published_date: Optional[str] = None
    title: Optional[str] = None
    credibility_weight: float = 0.7
    doc_id: str = Field(default="")

    def model_post_init(self, __context: Any) -> None:
        if not self.doc_id:
            self.doc_id = hashlib.md5(self.url.encode()).hexdigest()[:12]
            
class Chunk(BaseModel):
    """Represents a chunk of text for embedding."""
    text: str
    doc_id: str
    chunk_index: int
    metadata: Dict[str, Any]

class FactCheckResult(BaseModel):
    """Result of the fact-checking process."""
    summary: str
    verified_facts: List[str]
    conflicts: List[str]
    opinions_detected: List[str]
    bias_warnings: List[str]
    confidence_score: int
    confidence_explanation: str
    sources_used: List[str]
    missing_information: List[str]
    processing_time: float = 0.0

class SourceInfo(BaseModel):
    """Information about a processed source."""
    url: str
    source_name: str
    source_type: str
    title: str
    published_date: Optional[str] = None
    credibility_weight: float
    content_length: int
    status: str  # "success" or "failed"
    error_message: Optional[str] = None

class ValidateUrlRequest(BaseModel):
    url: str

class FactCheckRequest(BaseModel):
    urls: List[str]
