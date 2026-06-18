# Python Checksum API

This project provides a minimal FastAPI service with:

- A welcome route with participant information.
- A checksum route that accepts JSON and returns SHA-256 checksum text.
- Automated tests using FastAPI TestClient.

## API Endpoints

### 1) GET /
Returns a welcome message.

Example response:

```json
{
	"message": "Welcome to the Python Checksum API. Built by participant: Magham Sai Dhanush."
}
```

### 2) POST /generate
Accepts JSON with one field: `text`.
Returns SHA-256 checksum in JSON.

Request body:

```json
{
	"text": "hello"
}
```

Response body:

```json
{
	"checksum": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
}
```

## Code Explanation

- `GenerateRequest` (Pydantic model): validates input JSON and enforces non-empty `text`.
- `generate(text)` function: computes SHA-256 checksum from input text.
- `/generate` endpoint: receives `GenerateRequest`, calls `generate()`, returns `GenerateResponse`.
- `/` endpoint: provides a customized welcome message.

## Run the Application with Uvicorn

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Start server:

```bash
uvicorn main:app --reload
```

3. Open API docs in browser:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Run Tests

```bash
pytest -q
```
