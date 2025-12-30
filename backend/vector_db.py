import chromadb
from chromadb.config import Settings
from typing import List, Dict
from config import CHROMA_DB_PATH, CHROMA_COLLECTION_NAME
from embeddings import embedding_service

class VectorDatabase:
    """Wrapper for Chroma vector database operations"""
    
    def __init__(self):
        """Initialize Chroma client and get/create collection"""
        # Create client with persistent storage
        self.client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=CHROMA_COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"}
        )
    
    def add_movies(self, movies: List[Dict]) -> None:
        """
        Add movies to vector database
        
        Args:
            movies: List of movie dictionaries with 'id', 'title', 'description'
        """
        ids = []
        documents = []
        metadatas = []
        
        for movie in movies:
            ids.append(str(movie["id"]))
            documents.append(movie["description"])
            metadatas.append({
                "title": movie["title"],
                "genre": movie.get("genre", ""),
                "year": str(movie.get("year", ""))
            })
        
        # Generate embeddings
        embeddings = embedding_service.get_embeddings_batch(documents)
        
        # Add to collection
        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )
        
        print(f"Added {len(movies)} movies to vector database")
    
    def search(self, query: str, n_results: int = 5) -> List[Dict]:
        """
        Search for similar movies using semantic search
        
        Args:
            query: Search query string
            n_results: Number of results to return
            
        Returns:
            List of similar movies with scores
        """
        # Generate embedding for query
        query_embedding = embedding_service.get_embedding(query)
        
        # Search in Chroma
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            include=["documents", "metadatas", "distances"]
        )
        
        # Format results
        movies = []
        if results and results["ids"] and len(results["ids"]) > 0:
            for i, movie_id in enumerate(results["ids"][0]):
                movie = {
                    "id": movie_id,
                    "title": results["metadatas"][0][i]["title"],
                    "description": results["documents"][0][i],
                    "genre": results["metadatas"][0][i].get("genre", ""),
                    "year": results["metadatas"][0][i].get("year", ""),
                    "similarity_score": 1 - results["distances"][0][i]  # Convert distance to similarity
                }
                movies.append(movie)
        
        return movies
    
    def get_collection_size(self) -> int:
        """Get number of movies in database"""
        return self.collection.count()

# Create global instance
vector_db = VectorDatabase()
