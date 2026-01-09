# Fact Checker

A full-stack AI-powered fact-checking web application that allows users to submit
news article URLs or textual claims and receive a factual analysis, verdict, and explanation.

## Features
- Multi-source analysis (URLs and text input)
- Fact verification using AI
- Bias detection and source credibility scoring
- Real-time processing pipeline
- Interactive web interface

## Tech Stack
- Backend: FastAPI (Python 3.11)
- Frontend: HTML, CSS, JavaScript (React/Vite)
- LLM Provider: Groq
- Embeddings: SentenceTransformers (all-MiniLM-L6-v2)
- Vector Store: ChromaDB
- API Framework: FastAPI
- Testing: Pytest

## Architecture Overview
The application follows a modern client-server architecture:
1. **Frontend**: A Single Page Application (SPA) handling user input and displaying results.
2. **Backend**: A FastAPI server exposing REST endpoints.
3. **Pipeline**:
   - **Extraction**: Scrapes content from provided URLs.
   - **Chunking**: Splits text into manageable segments.
   - **Embedding**: Converts text chunks into vector embeddings.
   - **Retrieval**: Uses ChromaDB to find relevant context.
   - **Analysis**: Uses Groq LLM to verify claims against retrieved context.

## Project Structure
```text
fact-checker/
├── backend/            # FastAPI application
│   ├── app/
│   │   ├── routers/    # API endpoints
│   │   ├── services/   # Business logic
│   │   └── models/     # Pydantic schemas
│   ├── main.py         # Entry point
│   ├── config.py       # Configuration
│   └── requirements.txt
├── frontend/           # React application
│   ├── src/
│   ├── public/
│   └── package.json
└── README.md
```

## Setup Instructions

### Prerequisites
- Python 3.11+
- Node.js 18+
- Groq API Key

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment:
   Create a `.env` file in `backend/` with:
   ```text
   GROQ_API_KEY=your_api_key_here
   GROQ_MODEL=llama-3.1-8b-instant
   ```

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```

## Environment Variables
The backend requires a `.env` file with the following variables:
- `GROQ_API_KEY`: Your Groq API key
- `GROQ_MODEL`: Model name (default: llama-3.1-8b-instant)
- `MAX_URLS`: Maximum URLs per request (default: 10)

## Running the Application

### Backend
Start the API server:
```bash
# From backend directory
uvicorn main:app --reload --port 5000
```
Server runs at `http://localhost:5000`.

### Frontend
Start the development server:
```bash
# From frontend directory
npm run dev
```
Application runs at `http://localhost:8080`.

## API Example

**Endpoint**: `POST /api/fact-check`

**Request**:
```json
{
  "urls": ["https://example.com/news-article"],
  "claim": "Verify this news"
}
```

**Response**:
```json
{
  "verdict": "Verified",
  "confidence_score": 0.95,
  "summary": "The claims in the article are supported by multiple sources...",
  "sources": []
}
```

## Testing
Run backend tests:
```bash
# From backend directory
pytest
```

## Known Limitations
- Analysis depends on public web accessibility of URLs.
- Rate limits apply based on Groq API tier.

## Future Improvements
- User authentication and history.
- PDF document support.
- Browser extension.

## License
MIT