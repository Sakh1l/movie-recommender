from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import sys
import os

# Add parent directory to path so we can import config
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import API_HOST, API_PORT
from movie_loader import initialize_vector_db
from routes.health import router as health_router
from routes.search import router as search_router

# Initialize FastAPI app
app = FastAPI(
    title="Movie Recommender API",
    description="Semantic search and recommendation system for movies",
    version="1.0.0"
)

# Add CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health_router)
app.include_router(search_router)

# Mount frontend static files
app.mount("/", StaticFiles(directory="../frontend", html=True), name="frontend")

@app.on_event("startup")
async def startup_event():
    """Initialize vector database on startup"""
    print("Starting up... Initializing vector database")
    initialize_vector_db()
    print("Startup complete!")

if __name__ == "__main__":
    import uvicorn
    
    print(f"Starting FastAPI server on {API_HOST}:{API_PORT}")
    uvicorn.run(
        app,
        host=API_HOST,
        port=API_PORT,
        reload=True
    )
