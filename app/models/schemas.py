"""
Data Models and Schemas
"""
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any, Optional
import hashlib


@dataclass
class Document:
    """Represents a processed document with metadata."""
    content: str
    source_type: str  # "news" or "youtube"
    source_name: str
    url: str
    published_date: Optional[str] = None
    title: Optional[str] = None
    credibility_weight: float = 0.7
    doc_id: str = ""
    
    def __post_init__(self):
        if not self.doc_id:
            self.doc_id = hashlib.md5(self.url.encode()).hexdigest()[:12]
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class Chunk:
    """Represents a text chunk for embedding."""
    text: str
    doc_id: str
    chunk_index: int
    metadata: Dict[str, Any]
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class FactCheckResult:
    """Final fact-checking result."""
    summary: str
    verified_facts: List[str]
    conflicts: List[str]
    opinions_detected: List[str]
    bias_warnings: List[str]
    confidence_score: int
    confidence_explanation: str
    sources_used: List[str]
    missing_information: List[str] = field(default_factory=list)
    processing_time: float = 0.0
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "summary": self.summary,
            "verified_facts": self.verified_facts,
            "conflicts": self.conflicts,
            "opinions_detected": self.opinions_detected,
            "bias_warnings": self.bias_warnings,
            "confidence_score": self.confidence_score,
            "confidence_explanation": self.confidence_explanation,
            "sources_used": self.sources_used,
            "missing_information": self.missing_information,
            "processing_time": round(self.processing_time, 2)
        }


@dataclass
class SourceInfo:
    """Information about a processed source."""
    url: str
    source_name: str
    source_type: str
    title: str
    published_date: Optional[str]
    credibility_weight: float
    content_length: int
    status: str  # "success", "failed", "partial"
    error_message: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)