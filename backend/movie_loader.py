import json
from typing import List, Dict
from config import MOVIES_DATA_PATH
from vector_db import vector_db

def load_movies_from_json(filepath: str) -> List[Dict]:
    """
    Load movies from JSON file
    
    Args:
        filepath: Path to movies.json file
        
    Returns:
        List of movie dictionaries
    """
    try:
        with open(filepath, 'r') as f:
            movies = json.load(f)
        print(f"Loaded {len(movies)} movies from {filepath}")
        return movies
    except FileNotFoundError:
        print(f"Error: {filepath} not found")
        return []
    except json.JSONDecodeError:
        print(f"Error: {filepath} is not valid JSON")
        return []

def initialize_vector_db():
    """
    Initialize vector database by loading movies from JSON
    """
    # Check if database already has movies
    existing_count = vector_db.get_collection_size()
    
    if existing_count > 0:
        print(f"Vector database already initialized with {existing_count} movies. Skipping initialization.")
        return
    
    # Load movies from JSON
    movies = load_movies_from_json(MOVIES_DATA_PATH)
    
    if not movies:
        print("Warning: No movies loaded. Database is empty.")
        return
    
    # Add movies to vector database
    vector_db.add_movies(movies)
    print(f"Vector database initialization complete. Total movies: {vector_db.get_collection_size()}")

if __name__ == "__main__":
    initialize_vector_db()
