# KPA Form Data Backend Assignment

## Candidate: Yugansh Tyagi

## Overview
FastAPI backend implementing two selected APIs from the KPA assignment:
1. **POST /form_data** - Create form data with file upload.
2. **GET /form_data/{id}** - Retrieve form data by ID.

## Tech Stack
- Python 3.10+
- FastAPI (auto OpenAPI/Swagger)
- PostgreSQL
- SQLAlchemy (ORM)
- Pydantic for validation
- Uvicorn ASGI server
- python-dotenv for environment config
- Docker & docker-compose (optional/bonus)

## Key Features Implemented
- Exact POST/GET flow with file upload and retrieval.
- Input validation with clear error responses.
- Environment-based configuration via `.env`.
- Dockerized service with PostgreSQL.
- Sample Postman collection including real example responses.
- Structured error format:
  ```json
  { "detail": "<message>", "code": "<optional_code>" }
  ```

## Setup Instructions

1. **Clone / Extract**
   ```bash
   unzip yourname_kpa_assignment_full.zip
   cd kpa_assignment_full
   ```

2. **Create .env**
   Copy template:
   ```bash
   cp .env.example .env
   ```
   Edit `.env` to point to your PostgreSQL. Example:
   ```
   DATABASE_URL=postgresql+psycopg2://postgres:password@localhost:5432/kpa_db
   ```

3. **Without Docker (manual)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```

4. **With Docker (recommended)**
   ```bash
   docker compose up --build
   ```
   This brings up the API and PostgreSQL. The API will be at `http://localhost:8000`.

5. **Postman**
   Import `KPA_form_data_test.postman_collection.json`.
   Execute `Create Form Data` then `Get Form Data by ID`. Saved example responses are included.

## API Details

### POST /form_data
- **Content-Type:** multipart/form-data  
- **Fields:**
  - `name`: string (required)
  - `description`: string (optional)
  - `file`: binary file (required)
- **Success Response:**
  - Status: 201
  - Body:
    ```json
    {
      "id": 1,
      "name": "Test Name",
      "description": "Sample description",
      "filename": "example.txt",
      "filepath": "uploads/example.txt",
      "created_at": "2025-08-04T00:00:00"
    }
    ```

### GET /form_data/{id}
- **Path Param:** `id` integer
- **Success Response:** 200 with same object as above.
- **Error:** 404 if not found.

## Assumptions & Limitations
- No authentication (can be added).
- Files stored locally, not on external object storage.
- File size/type validation is basic.
- Swagger spec was approximated; adjust model if exact spec differs.

## Submission
Zip the folder, rename to include your name (e.g., `rohan_kpa_assignment.zip`), and submit per instructions.

## Demo Script Suggestion
1. Show `.env` with DB URL.
2. Start server (or docker compose).
3. In Postman, run POST to create form data with a sample file.
4. Show response and database row.
5. Run GET with returned `id`.
6. Show successful retrieval.
