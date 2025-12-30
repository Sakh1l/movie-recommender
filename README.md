# Movie Recommender System

A semantic search and movie recommendation system built with FastAPI, Chroma vector database, and Hugging Face Inference API.

## Features

- **Semantic Search**: Search movies using natural language descriptions (e.g., "space adventure", "crime thriller")
- **Movie Recommendations**: Find similar movies based on a movie title
- **Vector Database**: Uses Chroma for efficient semantic similarity search
- **Fast API**: Built with FastAPI for high performance
- **Simple UI**: Vanilla JavaScript frontend with no dependencies

## Architecture
```
Frontend (Vanilla JS)
    ↓
FastAPI Backend
    ├─ Embedding Service (Hugging Face API)
    ├─ Vector Database (Chroma)
    └─ Movie Data Cache
```

## Prerequisites

- Python 3.11+
- Hugging Face API Key (free at https://huggingface.co/settings/tokens)
- Git

## Local Setup

### 1. Clone the Repository
```bash
git clone https://github.com/Sakh1l/movie-recommender.git
cd movie-recommender
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Environment Variables

Create a `.env` file in the root directory:
```
HF_API_KEY=your_hugging_face_api_key_here
```

### 5. Run the Backend
```bash
cd backend
python main.py
```

The API will start at `http://localhost:8000`

### 6. Access the Frontend

Open your browser and go to:
```
http://localhost:8000
```

## API Endpoints

### Health Check
```
GET /health
```

### Search Movies
```
GET /api/search?query=space+adventure&limit=5
```

**Parameters:**
- `query` (required): Search query string
- `limit` (optional): Number of results (1-20, default: 5)

**Response:**
```json
{
  "status": "success",
  "query": "space adventure",
  "count": 5,
  "results": [
    {
      "id": "1",
      "title": "Inception",
      "description": "...",
      "genre": "Science Fiction",
      "year": "2010",
      "similarity_score": 0.85
    }
  ]
}
```

### Get Recommendations
```
GET /api/recommend?movie_title=Inception&limit=5
```

**Parameters:**
- `movie_title` (required): Movie title to find similar movies for
- `limit` (optional): Number of results (1-20, default: 5)

**Response:**
```json
{
  "status": "success",
  "movie": "Inception",
  "count": 5,
  "recommendations": [...]
}
```

## Running with Docker

### Build and Run
```bash
docker-compose up --build
```

The application will be available at `http://localhost:8000`

## Project Structure
```
movie-recommender/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration
│   ├── embeddings.py        # Embedding service
│   ├── vector_db.py         # Vector database
│   ├── movie_loader.py      # Movie data loader
│   ├── routes/
│   │   ├── search.py        # Search endpoints
│   │   └── health.py        # Health check
│   └── data/
│       └── movies.json      # Movie dataset
├── frontend/
│   ├── index.html           # Main UI
│   ├── style.css            # Styling
│   └── script.js            # Frontend logic
├── requirements.txt         # Python dependencies
├── Dockerfile               # Docker configuration
├── docker-compose.yml       # Docker compose config
└── README.md                # This file
```

## How It Works

1. **User enters a search query** in the web interface
2. **Query is sent to FastAPI backend** via HTTP request
3. **Embedding Service** converts the query text to a vector using Hugging Face API
4. **Vector Database (Chroma)** performs semantic search against stored movie vectors
5. **Similar movies are returned** and displayed to the user
6. **Similarity scores** show how relevant each result is (0-100%)

## Dataset

The system comes with 15 sample movies covering various genres. You can expand this by adding more movies to `backend/data/movies.json` in this format:
```json
{
  "id": 1,
  "title": "Movie Title",
  "genre": "Genre",
  "year": 2024,
  "description": "Movie description..."
}
```

## Technologies Used

- **Backend**: FastAPI, Uvicorn
- **Vector DB**: Chroma
- **Embeddings**: Hugging Face Inference API
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Containerization**: Docker, Docker Compose

## Development in Gitpod

Click the button below to open in Gitpod:

[![Open in Gitpod](https://gitpod.io/button/open-in-gitpod.svg)](https://gitpod.io/#https://github.com/Sakh1l/movie-recommender)

## Troubleshooting

### "HF_API_KEY not set"
- Make sure `.env` file exists in the root directory
- Verify your Hugging Face API key is correct
- Restart the FastAPI server

### "No movies found"
- Ensure `backend/data/movies.json` exists
- Check that the database initialization completed (check terminal logs)
- Try a different search query

### "Connection refused" errors
- Make sure FastAPI is running on port 8000
- Check that no other service is using port 8000
- Try restarting the backend

## Future Enhancements

- [ ] Add more movies to the dataset
- [ ] Implement user ratings and feedback
- [ ] Add advanced filtering (by genre, year, rating)
- [ ] Deploy to cloud (Heroku, Railway, etc.)
- [ ] Add movie images and external links
- [ ] Implement caching for faster searches

## License

MIT License - feel free to use this project for learning and personal projects.

## Support

If you encounter any issues, please:
1. Check the troubleshooting section above
2. Review the terminal logs for error messages
3. Open an issue on GitHub

---

Built with ❤️ for learning semantic search and vector databases
