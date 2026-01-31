# BrainFog API - Swagger Documentation

## Overview

The BrainFog API is a RESTful API for managing thoughts and memories with AI-powered semantic search and natural language processing capabilities. The API is built with FastAPI and provides automatic Swagger UI documentation.

## Base URL

```
http://localhost:8001
```

## API Endpoints

### 1. Health Check

**GET** `/health`

Check if the API is running and healthy.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-01-31T08:41:28.689572"
}
```

---

### 2. Root Endpoint

**GET** `/`

Get API information and documentation links.

**Response:**
```json
{
  "name": "BrainFog API",
  "version": "0.1.0",
  "description": "AI Personal Assistant API for managing thoughts and memories",
  "docs": "/docs",
  "api_prefix": "/api"
}
```

---

## Memory Management Endpoints

### 3. Create Memory

**POST** `/api/memory`

Create a new memory with associated keywords.

**Request Body:**
```json
{
  "memory": "I met Alice at the conference. She is a machine learning engineer at Google.",
  "keywords": ["alice", "google", "conference", "machine learning"]
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "memory": "I met Alice at the conference. She is a machine learning engineer at Google.",
  "timestamp": "2026-01-31T08:41:33.935923",
  "keywords": [
    {
      "id": 1,
      "word": "alice"
    },
    {
      "id": 2,
      "word": "google"
    },
    {
      "id": 3,
      "word": "conference"
    },
    {
      "id": 4,
      "word": "machine learning"
    }
  ]
}
```

---

### 4. List Memories

**GET** `/api/memory`

Retrieve all memories with optional pagination.

**Query Parameters:**
- `limit` (integer, optional, default: 100) - Maximum number of memories to return
- `offset` (integer, optional, default: 0) - Number of memories to skip

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "memory": "I met Alice at the conference...",
    "timestamp": "2026-01-31T08:41:33.935923",
    "keywords": [...]
  }
]
```

---

### 5. Get Specific Memory

**GET** `/api/memory/{memory_id}`

Retrieve a specific memory by ID.

**Path Parameters:**
- `memory_id` (integer, required) - The ID of the memory to retrieve

**Response (200 OK):**
```json
{
  "id": 1,
  "memory": "I met Alice at the conference...",
  "timestamp": "2026-01-31T08:41:33.935923",
  "keywords": [...]
}
```

**Error Response (404 Not Found):**
```json
{
  "detail": "Memory with ID 999 not found"
}
```

---

### 6. Update Memory

**PUT** `/api/memory/{memory_id}`

Update an existing memory and its keywords.

**Path Parameters:**
- `memory_id` (integer, required) - The ID of the memory to update

**Request Body:**
```json
{
  "memory": "I met Alice at the conference. She is a senior machine learning engineer at Google working on LLMs.",
  "keywords": ["alice", "google", "conference", "machine learning", "llm"]
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "memory": "I met Alice at the conference. She is a senior machine learning engineer at Google working on LLMs.",
  "timestamp": "2026-01-31T08:41:33.935923",
  "keywords": [...]
}
```

---

### 7. Delete Memory

**DELETE** `/api/memory/{memory_id}`

Delete a memory by ID.

**Path Parameters:**
- `memory_id` (integer, required) - The ID of the memory to delete

**Response (204 No Content)**

No response body on successful deletion.

---

## Search Endpoints

### 8. Search Memories (POST)

**POST** `/api/search`

Search memories by keywords or text content.

**Request Body:**
```json
{
  "query": "google"
}
```

**Response (200 OK):**
```json
{
  "query": "google",
  "results": [
    {
      "id": 1,
      "memory": "I met Alice at the conference...",
      "timestamp": "2026-01-31T08:41:33.935923",
      "keywords": [...]
    }
  ],
  "count": 1
}
```

---

### 9. Search Memories (GET)

**GET** `/api/search`

Search memories by query string parameter.

**Query Parameters:**
- `q` (string, required) - The search query

**Response (200 OK):**
```json
{
  "query": "google",
  "results": [...],
  "count": 1
}
```

---

## AI Query Endpoint

### 10. Process Query

**POST** `/api/query`

Send a natural language query to the AI assistant. The AI will search for relevant memories and generate a context-aware response.

**Request Body:**
```json
{
  "query": "Tell me about Alice and what she does",
  "context": "I want to know about her technical expertise"
}
```

**Parameters:**
- `query` (string, required) - The natural language question or query
- `context` (string, optional) - Additional context to help the AI provide a more specific response

**Response (200 OK):**
```json
{
  "query": "Tell me about Alice and what she does",
  "response": "Alice is a senior machine learning engineer at Google working on large language models and AI safety. She has expertise in distributed systems and cloud architecture.",
  "relevant_memories": [
    {
      "id": 1,
      "memory": "I met Alice at the conference...",
      "timestamp": "2026-01-31T08:41:33.935923",
      "similarity": 0.85
    }
  ],
  "category": "recall"
}
```

**Response Fields:**
- `query` - The original query
- `response` - The AI-generated response
- `relevant_memories` - List of memories used to generate the response, ordered by relevance
- `category` - The type of response ("recall" for successful queries, "error" for failures)

---

## Data Models

### MemoryCreate

Request model for creating a memory.

```json
{
  "memory": "string (required)",
  "keywords": ["string"]
}
```

### MemoryResponse

Response model for memory operations.

```json
{
  "id": "integer",
  "memory": "string",
  "timestamp": "string (ISO 8601 format)",
  "keywords": [
    {
      "id": "integer",
      "word": "string"
    }
  ]
}
```

### MemoryUpdate

Request model for updating a memory.

```json
{
  "memory": "string (required)",
  "keywords": ["string"]
}
```

### SearchRequest

Request model for searching memories.

```json
{
  "query": "string (required)"
}
```

### SearchResponse

Response model for search results.

```json
{
  "query": "string",
  "results": [
    {
      "id": "integer",
      "memory": "string",
      "timestamp": "string",
      "keywords": [...]
    }
  ],
  "count": "integer"
}
```

### QueryRequest

Request model for AI queries.

```json
{
  "query": "string (required)",
  "context": "string (optional)"
}
```

### QueryResponse

Response model for AI query results.

```json
{
  "query": "string",
  "response": "string",
  "relevant_memories": [
    {
      "id": "integer",
      "memory": "string",
      "timestamp": "string",
      "similarity": "number"
    }
  ],
  "category": "string"
}
```

---

## HTTP Status Codes

| Code | Description |
|------|-------------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 204 | No Content - Successful deletion |
| 400 | Bad Request - Invalid request parameters |
| 404 | Not Found - Resource not found |
| 422 | Unprocessable Entity - Validation error |
| 500 | Internal Server Error - Server error |

---

## Error Handling

All error responses follow this format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

For validation errors (422):

```json
{
  "detail": [
    {
      "loc": ["body", "memory"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

---

## Authentication

Currently, the API does not require authentication. In future versions, API key or JWT authentication may be added.

---

## Rate Limiting

No rate limiting is currently implemented. Rate limiting may be added in future versions.

---

## Pagination

The `/api/memory` endpoint supports pagination using `limit` and `offset` query parameters:

```
GET /api/memory?limit=10&offset=20
```

This will return 10 memories starting from the 21st memory.

---

## Semantic Search

The `/api/query` endpoint uses semantic search powered by the Granite embedding model to find relevant memories. The similarity score ranges from 0 to 1, where 1 indicates perfect semantic similarity.

---

## Accessing Swagger UI

The interactive Swagger UI documentation is available at:

```
http://localhost:8001/docs
```

The ReDoc alternative documentation is available at:

```
http://localhost:8001/redoc
```

The OpenAPI schema in JSON format is available at:

```
http://localhost:8001/openapi.json
```

---

## Example Usage

### Creating a Memory

```bash
curl -X POST http://localhost:8001/api/memory \
  -H "Content-Type: application/json" \
  -d '{
    "memory": "I learned FastAPI today. It is a modern web framework for building APIs with Python.",
    "keywords": ["fastapi", "python", "web framework"]
  }'
```

### Querying the AI

```bash
curl -X POST http://localhost:8001/api/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What did I learn about web frameworks?"
  }'
```

### Searching Memories

```bash
curl -X GET "http://localhost:8001/api/search?q=fastapi"
```

---

## Technology Stack

- **Framework**: FastAPI 0.104.1
- **Server**: Uvicorn 0.24.0
- **Database**: SQLite with SQLAlchemy ORM
- **AI Model**: gpt-4.1-mini (OpenAI)
- **Embeddings**: Granite embedding model (via Ollama)
- **Semantic Search**: Cosine similarity with vector embeddings

---

## Version History

- **v0.1.0** (2026-01-31) - Initial release with core memory management and AI query features

---

## Support

For issues, questions, or feature requests, please refer to the project documentation or contact the development team.
