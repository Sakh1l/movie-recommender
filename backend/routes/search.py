from fastapi import APIRouter, Query
from typing import List, Dict
from vector_db import vector_db

router = APIRouter(prefix="/api", tags=["search"])

@router.get("/search")
async def search_movies(
    query: str = Query(..., min_length=1, max_length=500),
    limit: int = Query(5, ge=1, le=20)
) -> Dict:
    """
    Search for movies using semantic search
    
    Args:
        query: Search query string
        limit: Number of results to return (1-20)
        
    Returns:
        Dictionary with search results
    """
    try:
        results = vector_db.search(query=query, n_results=limit)
        
        return {
            "status": "success",
            "query": query,
            "count": len(results),
            "results": results
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "query": query,
            "results": []
        }

@router.get("/recommend")
async def recommend_movies(
    movie_title: str = Query(..., min_length=1, max_length=200),
    limit: int = Query(5, ge=1, le=20)
) -> Dict:
    """
    Get movie recommendations similar to a given movie
    
    Args:
        movie_title: Title of the movie to find similar movies for
        limit: Number of results to return (1-20)
        
    Returns:
        Dictionary with recommended movies
    """
    try:
        # Use movie title as query for semantic search
        results = vector_db.search(query=movie_title, n_results=limit + 1)
        
        # Remove the exact match if it exists (first result)
        if results and results[0]["title"].lower() == movie_title.lower():
            results = results[1:]
        
        # Trim to limit
        results = results[:limit]
        
        return {
            "status": "success",
            "movie": movie_title,
            "count": len(results),
            "recommendations": results
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "movie": movie_title,
            "recommendations": []
        }
