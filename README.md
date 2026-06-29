# Modern URL Shortener

A high-performance, cleanly architected URL shortener built with FastAPI, SQLite, and Vanilla JS/CSS featuring a modern glassmorphic design.

## Features

- Shorten long URLs instantly
- Custom URL aliases support
- Expiration dates for links
- Click tracking analytics
- Premium and responsive user interface
- Clean Architecture (Routing -> Services -> Models)
- RESTful API endpoints

## Architecture

Please see `docs/architecture.md` for a detailed breakdown of the system design.

## Requirements

- Python 3.9+

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\Activate.ps1
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy environment variables and adjust if needed:
   ```bash
   cp .env.example .env
   ```
5. Run the application:
   ```bash
   uvicorn src.main:app --reload
   ```
6. Access the UI at `http://localhost:8000`
7. Access the API Docs at `http://localhost:8000/api/v1/docs`

## Running Tests

Run the test suite using pytest:
```bash
pytest
```

## API Endpoints

### `POST /api/v1/shorten`
Create a new shortened URL.
**Payload:**
```json
{
  "original_url": "https://example.com/very-long-url-path",
  "custom_alias": "my-alias", // Optional
  "expires_at": "2026-12-31T23:59:59Z" // Optional
}
```

### `GET /api/v1/stats/{short_id}`
Get statistics for a shortened URL.

### `GET /{short_id}`
Redirects to the original URL and increments the click counter.
