"""
Fact-Check Pipeline Service
Main orchestrator for the fact-checking workflow
"""
import time
from typing import List, Tuple
from flask import current_app

from app.models import Document, FactCheckResult, SourceInfo
from app.services.extractor import TextExtractor
from app.services.chunker import TextChunker
from app.services.vector_store import VectorStore
from app.services.groq_service import GroqService
from app.services.analyzer import FactCheckAnalyzer


class FactCheckPipeline:
    """Main orchestrator for the fact-checking pipeline."""
    
    def __init__(self, session_id: str = None):
        self.session_id = session_id
        self.extractor = None
        self.chunker = None
        self.vector_store = None
        self.groq_service = None
        self.analyzer = None
        self.source_infos: List[SourceInfo] = []
    
    def initialize(self):
        """Initialize all pipeline components."""
        current_app.logger.info("Initializing pipeline components...")
        
        self.extractor = TextExtractor()
        self.chunker = TextChunker()
        self.vector_store = VectorStore(session_id=self.session_id)
        self.groq_service = GroqService()
        self.analyzer = FactCheckAnalyzer(self.vector_store, self.groq_service)
        
        current_app.logger.info("Pipeline initialized successfully")
    
    def process_urls(self, urls: List[str]) -> Tuple[FactCheckResult, List[SourceInfo]]:
        """Process URLs and perform fact-checking."""
        start_time = time.time()
        
        # Initialize components
        self.initialize()
        
        # Step 1: Extract content
        current_app.logger.info(f"Extracting content from {len(urls)} URLs...")
        documents = []
        
        for url in urls:
            doc = self.extractor.extract(url)
            
            if doc:
                documents.append(doc)
                self.source_infos.append(SourceInfo(
                    url=url,
                    source_name=doc.source_name,
                    source_type=doc.source_type,
                    title=doc.title or "",
                    published_date=doc.published_date,
                    credibility_weight=doc.credibility_weight,
                    content_length=len(doc.content),
                    status="success"
                ))
            else:
                self.source_infos.append(SourceInfo(
                    url=url,
                    source_name="Unknown",
                    source_type="unknown",
                    title="",
                    published_date=None,
                    credibility_weight=0,
                    content_length=0,
                    status="failed",
                    error_message="Failed to extract content"
                ))
        
        if not documents:
            raise ValueError("No content could be extracted from the provided URLs")
        
        current_app.logger.info(f"Successfully extracted {len(documents)}/{len(urls)} sources")
        
        # Step 2: Chunk documents
        current_app.logger.info("Chunking documents...")
        all_chunks = self.chunker.chunk_documents(documents)
        current_app.logger.info(f"Created {len(all_chunks)} chunks")
        
        # Step 3: Store in vector database
        current_app.logger.info("Storing embeddings...")
        self.vector_store.add_chunks(all_chunks)
        
        # Step 4: Add documents to analyzer
        self.analyzer.add_documents(documents)
        
        # Step 5: Perform analysis
        current_app.logger.info("Performing analysis...")
        result = self.analyzer.analyze()
        
        # Add processing time
        result.processing_time = time.time() - start_time
        
        # Cleanup
        self.cleanup()
        
        return result, self.source_infos
    
    def cleanup(self):
        """Clean up resources."""
        if self.vector_store:
            self.vector_store.cleanup()