import requests
from typing import List
from config import HF_API_KEY, HF_API_URL, EMBEDDING_DIMENSION

class EmbeddingService:
    """Service to generate embeddings using Hugging Face Inference API"""
    
    def __init__(self):
        self.api_key = HF_API_KEY
        self.api_url = HF_API_URL
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    def get_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for a single text using HF API
        
        Args:
            text: Input text to embed
            
        Returns:
            List of floats representing the embedding vector
        """
        if not self.api_key:
            raise ValueError("HF_API_KEY not set. Please set it as environment variable.")
        
        payload = {"inputs": text}
        
        try:
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            
            # HF returns list of lists, we take the first one
            embedding = response.json()[0]
            return embedding
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error calling Hugging Face API: {str(e)}")
    
    def get_embeddings_batch(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts
        
        Args:
            texts: List of text strings to embed
            
        Returns:
            List of embedding vectors
        """
        embeddings = []
        for text in texts:
            embedding = self.get_embedding(text)
            embeddings.append(embedding)
        
        return embeddings

# Create global instance
embedding_service = EmbeddingService()
