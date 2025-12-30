import os
from dotenv import load_dotenv

load_dotenv()

# Hugging Face API Configuration
HF_API_KEY = os.getenv("HF_API_KEY", "")
HF_API_URL = "https://api-inference.huggingface.co/models/sentence-transformers/all-MiniLM-L6-v2"

# Chroma Database Configuration
CHROMA_DB_PATH = "./chroma_db"
CHROMA_COLLECTION_NAME = "movies"

# FastAPI Configuration
API_HOST = "0.0.0.0"
API_PORT = 8000

# Movie Data Configuration
MOVIES_DATA_PATH = "./backend/data/movies.json"

# Embedding Configuration
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDING_DIMENSION = 384
