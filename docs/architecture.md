# URL Shortener Architecture

This document describes the architectural decisions and patterns used in the URL Shortener project.

## Clean Architecture Implementation

The project follows a modular, layered structure to separate concerns and ensure maintainability:

1. **API / Routing Layer (`src/api/`)**
   - Handles HTTP requests and responses.
   - Depends on the Services layer for business logic.
   - Validates incoming data via Pydantic schemas.

2. **Services Layer (`src/services/`)**
   - Contains core business logic (e.g., generating short codes, validating aliases, incrementing clicks).
   - Operates independently of the HTTP layer.
   - Interacts with the Database layer.

3. **Data Access / Models Layer (`src/models/` & `src/database/`)**
   - Defines SQLAlchemy models and handles direct database transactions.

4. **Schemas Layer (`src/schemas/`)**
   - Pydantic models for data validation, serialization, and API documentation.

## Database Schema (SQLite)

Table: `urls`
- `id` (PK): Integer
- `original_url`: String, Indexed
- `short_id`: String, Unique, Indexed
- `custom_alias`: String, Nullable, Unique
- `created_at`: DateTime
- `expires_at`: DateTime, Nullable
- `clicks`: Integer
- `is_active`: Boolean

## Frontend Architecture

- **Server-Side Rendering:** Uses Jinja2 templates via FastAPI.
- **Vanilla CSS:** Implements a modern "Glassmorphism" UI design using CSS variables, custom animations, and responsive grid layouts without relying on heavy CSS frameworks.
- **Vanilla JS:** Uses asynchronous `fetch` for API communication, managing state directly through DOM manipulation.

## Security Considerations

- Input validation is strictly enforced using Pydantic.
- Cross-Site Request Forgery (CSRF) and Cross-Origin Resource Sharing (CORS) can be easily configured in `src/main.py`.
- Thread-safety with SQLite is configured using `check_same_thread=False` within the sessionmaker.
