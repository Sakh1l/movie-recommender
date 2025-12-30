const API_BASE_URL = window.location.origin;
const SEARCH_INPUT = document.getElementById("searchInput");
const SEARCH_BTN = document.getElementById("searchBtn");
const RESULTS_SECTION = document.getElementById("resultsSection");
const RESULTS_LIST = document.getElementById("resultsList");
const RESULTS_TITLE = document.getElementById("resultsTitle");
const STATUS_MESSAGE = document.getElementById("statusMessage");
const LOADING_SPINNER = document.getElementById("loadingSpinner");
const DB_INFO = document.getElementById("dbInfo");
const SEARCH_TYPE_RADIOS = document.querySelectorAll("input[name='searchType']");

// Load database info on page load
document.addEventListener("DOMContentLoaded", () => {
    loadDatabaseInfo();
    setupEventListeners();
});

// Setup event listeners
function setupEventListeners() {
    SEARCH_BTN.addEventListener("click", handleSearch);
    SEARCH_INPUT.addEventListener("keypress", (e) => {
        if (e.key === "Enter") handleSearch();
    });
}

// Load and display database info
async function loadDatabaseInfo() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        const data = await response.json();
        
        if (data.status === "healthy") {
            DB_INFO.textContent = `✓ Database connected | ${data.database.movies_count} movies available`;
            DB_INFO.style.color = "#2e7d32";
        } else {
            DB_INFO.textContent = "✗ Database connection error";
            DB_INFO.style.color = "#c62828";
        }
    } catch (error) {
        DB_INFO.textContent = "✗ Unable to connect to API";
        DB_INFO.style.color = "#c62828";
        console.error("Error loading database info:", error);
    }
}

// Main search handler
async function handleSearch() {
    const query = SEARCH_INPUT.value.trim();
    
    if (!query) {
        showStatus("Please enter a search query", "error");
        return;
    }

    const searchType = document.querySelector("input[name='searchType']:checked").value;
    
    // Hide previous results
    RESULTS_SECTION.style.display = "none";
    STATUS_MESSAGE.style.display = "none";
    LOADING_SPINNER.style.display = "block";

    try {
        let response;
        
        if (searchType === "search") {
            // Semantic search
            response = await fetch(`${API_BASE_URL}/api/search?query=${encodeURIComponent(query)}&limit=10`);
            const data = await response.json();
            
            if (data.status === "success") {
                displaySearchResults(data);
            } else {
                showStatus(`Error: ${data.message}`, "error");
            }
        } else {
            // Recommendation search
            response = await fetch(`${API_BASE_URL}/api/recommend?movie_title=${encodeURIComponent(query)}&limit=10`);
            const data = await response.json();
            
            if (data.status === "success") {
                displayRecommendationResults(data);
            } else {
                showStatus(`Error: ${data.message}`, "error");
            }
        }
    } catch (error) {
        showStatus(`Network error: ${error.message}`, "error");
        console.error("Search error:", error);
    } finally {
        LOADING_SPINNER.style.display = "none";
    }
}

// Display search results
function displaySearchResults(data) {
    RESULTS_TITLE.textContent = `Search Results for "${data.query}"`;
    displayMovies(data.results);
}

// Display recommendation results
function displayRecommendationResults(data) {
    RESULTS_TITLE.textContent = `Movies similar to "${data.movie}"`;
    displayMovies(data.recommendations);
}

// Display movies in the results list
function displayMovies(movies) {
    if (!movies || movies.length === 0) {
        showStatus("No movies found. Try a different search.", "error");
        return;
    }

    RESULTS_LIST.innerHTML = "";
    
    movies.forEach((movie) => {
        const card = createMovieCard(movie);
        RESULTS_LIST.appendChild(card);
    });

    RESULTS_SECTION.style.display = "block";
    showStatus(`Found ${movies.length} movie(s)`, "success");
}

// Create a movie card element
function createMovieCard(movie) {
    const card = document.createElement("div");
    card.className = "movie-card";
    
    const similarity = movie.similarity_score ? (movie.similarity_score * 100).toFixed(1) : null;
    const scoreHTML = similarity ? `
        <div class="movie-score">
            <span>Relevance:</span>
            <div class="score-bar">
                <div class="score-fill" style="width: ${similarity}%"></div>
            </div>
            <span>${similarity}%</span>
        </div>
    ` : "";

    card.innerHTML = `
        <div class="movie-title">${escapeHtml(movie.title)}</div>
        <div class="movie-meta">
            <span class="movie-year">📅 ${movie.year || "N/A"}</span>
            ${movie.genre ? `<span class="movie-genre">${escapeHtml(movie.genre)}</span>` : ""}
        </div>
        <div class="movie-description">${escapeHtml(movie.description)}</div>
        ${scoreHTML}
    `;

    return card;
}

// Show status message
function showStatus(message, type) {
    STATUS_MESSAGE.textContent = message;
    STATUS_MESSAGE.className = `status-message ${type}`;
    STATUS_MESSAGE.style.display = "block";
}

// Escape HTML to prevent XSS
function escapeHtml(text) {
    const map = {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    };
    return text.replace(/[&<>"']/g, (char) => map[char]);
}
