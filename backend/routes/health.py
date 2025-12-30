from fastapi import APIRouter
from typing import Dict
from vector_db import vector_db

router = APIRouter(tags=["health"])

@router.get("/health")
async def health_check() -> Dict:
    """
    Health check endpoint to verify backend is running
    
    Returns:
        Dictionary with health status and database info
    """
    try:
        db_size = vector_db.get_collection_size()
        
        return {
            "status": "healthy",
            "service": "movie-recommender-api",
            "database": {
                "type": "Chroma",
                "movies_count": db_size
            }
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "service": "movie-recommender-api",
            "error": str(e)
        }

@router.get("/")
async def root() -> Dict:
    """Root endpoint"""
    return {
        "message": "Movie Recommender API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "search": "/api/search?query=your_query&limit=5",
            "recommend": "/api/recommend?movie_title=movie_name&limit=5"
        }
    }
