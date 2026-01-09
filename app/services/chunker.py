"""
Text Chunking Service
Splits documents into overlapping chunks for embedding
"""
import re
from typing import List
from flask import current_app

from app.models import Document, Chunk


class TextChunker:
    """Handles text chunking for embedding."""
    
    def __init__(self, chunk_size: int = None, overlap: int = None):
        self.chunk_size = chunk_size or current_app.config.get('CHUNK_SIZE', 1000)
        self.overlap = overlap or current_app.config.get('CHUNK_OVERLAP', 200)
    
    def chunk_document(self, document: Document) -> List[Chunk]:
        """Split document into overlapping chunks."""
        text = document.content
        chunks = []
        
        # Split by sentences
        sentences = re.split(r'(?<=[.!?])\s+', text)
        
        current_chunk = []
        current_length = 0
        chunk_index = 0
        
        for sentence in sentences:
            sentence_length = len(sentence)
            
            if current_length + sentence_length > self.chunk_size and current_chunk:
                # Save current chunk
                chunk_text = ' '.join(current_chunk)
                chunks.append(Chunk(
                    text=chunk_text,
                    doc_id=document.doc_id,
                    chunk_index=chunk_index,
                    metadata={
                        "source_type": document.source_type,
                        "source_name": document.source_name,
                        "url": document.url,
                        "published_date": document.published_date or "",
                        "title": document.title or "",
                        "credibility_weight": document.credibility_weight
                    }
                ))
                chunk_index += 1
                
                # Keep overlap
                overlap_length = 0
                overlap_sentences = []
                for s in reversed(current_chunk):
                    overlap_length += len(s)
                    overlap_sentences.insert(0, s)
                    if overlap_length >= self.overlap:
                        break
                
                current_chunk = overlap_sentences
                current_length = overlap_length
            
            current_chunk.append(sentence)
            current_length += sentence_length
        
        # Add final chunk
        if current_chunk:
            chunk_text = ' '.join(current_chunk)
            chunks.append(Chunk(
                text=chunk_text,
                doc_id=document.doc_id,
                chunk_index=chunk_index,
                metadata={
                    "source_type": document.source_type,
                    "source_name": document.source_name,
                    "url": document.url,
                    "published_date": document.published_date or "",
                    "title": document.title or "",
                    "credibility_weight": document.credibility_weight
                }
            ))
        
        return chunks
    
    def chunk_documents(self, documents: List[Document]) -> List[Chunk]:
        """Chunk multiple documents."""
        all_chunks = []
        for doc in documents:
            chunks = self.chunk_document(doc)
            all_chunks.extend(chunks)
        return all_chunks