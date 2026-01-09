"""
Vector Store Service
Manages Chroma vector database operations
"""
from typing import List, Dict, Any
import chromadb
from chromadb.config import Settings
import uuid

from app.models.schemas import Chunk
from app.services.embeddings import EmbeddingService
from config import settings


class VectorStore:
    """Manages Chroma vector database operations."""
    
    def __init__(self, session_id: str = None):
        self.embedding_service = EmbeddingService()
        self.session_id = session_id or str(uuid.uuid4())[:8]
        self.collection_name = f"fact_check_{self.session_id}"
        self.top_k = settings.TOP_K_RESULTS
        
        # Initialize Chroma (ephemeral)
        self.client = chromadb.Client(Settings(
            anonymized_telemetry=False,
            allow_reset=True
        ))
        
        self._init_collection()
    
    def _init_collection(self):
        """Initialize the collection."""
        try:
            self.client.delete_collection(self.collection_name)
        except:
            pass
        
        self.collection = self.client.create_collection(
            name=self.collection_name,
            metadata={"hnsw:space": "cosine"}
        )
    
    def add_chunks(self, chunks: List[Chunk]) -> int:
        """Add chunks to the vector store."""
        if not chunks:
            return 0
        
        texts = [chunk.text for chunk in chunks]
        embeddings = self.embedding_service.embed_texts(texts)
        
        ids = [f"{chunk.doc_id}_{chunk.chunk_index}" for chunk in chunks]
        metadatas = [chunk.metadata for chunk in chunks]
        
        self.collection.add(
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )
        
        return len(chunks)
    
    def search(self, query: str, top_k: int = None) -> List[Dict[str, Any]]:
        """Search for relevant chunks."""
        if top_k is None:
            top_k = self.top_k
        
        query_embedding = self.embedding_service.embed_text(query)
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k, self.collection.count()),
            include=["documents", "metadatas", "distances"]
        )
        
        formatted = []
        if results['ids']:
            for i in range(len(results['ids'][0])):
                formatted.append({
                    "id": results['ids'][0][i],
                    "text": results['documents'][0][i],
                    "metadata": results['metadatas'][0][i],
                    "distance": results['distances'][0][i],
                    "relevance_score": 1 - results['distances'][0][i]
                })
        
        return formatted
    
    def get_all(self) -> List[Dict[str, Any]]:
        """Get all documents."""
        results = self.collection.get(include=["documents", "metadatas"])
        
        documents = []
        if results['ids']:
            for i in range(len(results['ids'])):
                documents.append({
                    "id": results['ids'][i],
                    "text": results['documents'][i],
                    "metadata": results['metadatas'][i]
                })
        return documents
    
    def count(self) -> int:
        """Return number of items in collection."""
        return self.collection.count()
    
    def reset(self):
        """Reset the collection."""
        self._init_collection()
    
    def cleanup(self):
        """Clean up the collection."""
        try:
            self.client.delete_collection(self.collection_name)
        except:
            pass
