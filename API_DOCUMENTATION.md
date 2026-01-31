# BrainFog API Documentation

## Overview

The BrainFog backend is a FastAPI-based AI personal assistant that automatically extracts keywords and nametags from user memories, stores them in SQLite, and provides intelligent semantic search and query capabilities powered by OpenAI's language models and Granite embeddings.

**API Version**: 0.1.0  
**Base URL**: `http://localhost:8001`  
**Documentation**: `http://localhost:8001/docs` (Interactive Swagger UI)

---

## Core Features

1. **Automatic Keyword & Nametag Extraction**: When you create a memory, the backend uses OpenAI's API to automatically extract:
   - **Keywords**: Generic search terms (e.g., "conference", "software engineer", "project")
   - **Nametags**: Proper nouns and entities (e.g., "Alice", "Google", "Q1 2025")
   - **Refined Memory**: A polished version of your original input

2. **Semantic Search**: Uses Granite embeddings to find memories similar to your query

3. **AI-Powered Responses**: Generates natural language answers based on relevant memories

4. **Full CRUD Operations**: Create, read, update, and delete memories

---

## API Endpoints

### Memory Management

#### 1. Create Memory
**Endpoint**: `POST /api/memory`

Creates a new memory with automatic keyword and nametag extraction.

**Request Body**:
```json
{
  "memory": "I met Alice at the Google conference last Monday. She is a software engineer from California."
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "memory": "I met Alice at the Google conference last Monday. She is a software engineer from California.",
  "timestamp": "2026-01-31T09:17:51.236425",
  "keywords": [
    {"id": 1, "word": "conference"},
    {"id": 2, "word": "software engineer"},
    {"id": 3, "word": "meeting"},
    {"id": 4, "word": "technology"},
    {"id": 5, "word": "networking"}
  ],
  "nametags": [
    {"id": 1, "word": "Alice"},
    {"id": 2, "word": "Google"},
    {"id": 3, "word": "Monday"},
    {"id": 4, "word": "California"}
  ]
}
```

**How It Works**:
1. Backend receives the raw memory text
2. Sends it to OpenAI's gpt-4.1-mini model via Manus proxy
3. AI agent extracts keywords, nametags, and refines the memory
4. All data is stored in SQLite database
5. Response includes all extracted information

---

#### 2. List All Memories
**Endpoint**: `GET /api/memory`

Retrieves all stored memories with their keywords and nametags.

**Response** (200 OK):
```json
[
  {
    "id": 1,
    "memory": "I met Alice at the Google conference...",
    "timestamp": "2026-01-31T09:17:51.236425",
    "keywords": [...],
    "nametags": [...]
  }
]
```

---

#### 3. Get Specific Memory
**Endpoint**: `GET /api/memory/{memory_id}`

Retrieves a single memory by ID.

**Parameters**:
- `memory_id` (path, required): The ID of the memory to retrieve

**Response** (200 OK):
```json
{
  "id": 1,
  "memory": "I met Alice at the Google conference...",
  "timestamp": "2026-01-31T09:17:51.236425",
  "keywords": [...],
  "nametags": [...]
}
```

**Error Response** (404 Not Found):
```json
{"detail": "Memory with ID 999 not found"}
```

---

#### 4. Update Memory
**Endpoint**: `PUT /api/memory/{memory_id}`

Updates an existing memory. Keywords and nametags are re-extracted from the new content.

**Parameters**:
- `memory_id` (path, required): The ID of the memory to update

**Request Body**:
```json
{
  "memory": "I met Alice and Bob at the Google conference in San Francisco on Monday. Alice is a software engineer and Bob is a product manager."
}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "memory": "I met Alice and Bob at the Google conference in San Francisco on Monday. Alice is a software engineer and Bob is a product manager.",
  "timestamp": "2026-01-31T09:17:51.236425",
  "keywords": [
    {"id": 1, "word": "conference"},
    {"id": 2, "word": "software engineer"},
    {"id": 3, "word": "product manager"},
    {"id": 4, "word": "meeting"}
  ],
  "nametags": [
    {"id": 1, "word": "Alice"},
    {"id": 2, "word": "Bob"},
    {"id": 3, "word": "Google"},
    {"id": 4, "word": "San Francisco"}
  ]
}
```

---

#### 5. Delete Memory
**Endpoint**: `DELETE /api/memory/{memory_id}`

Deletes a memory and all associated keywords and nametags.

**Parameters**:
- `memory_id` (path, required): The ID of the memory to delete

**Response** (204 No Content)

---

### Search & Query

#### 6. Search Memories by Keyword
**Endpoint**: `GET /api/search` or `POST /api/search`

Searches memories by keyword match.

**Query Parameters** (GET):
- `q` (required): The search keyword

**Request Body** (POST):
```json
{
  "query": "machine learning"
}
```

**Response** (200 OK):
```json
{
  "query": "machine learning",
  "results": [
    {
      "id": 3,
      "memory": "I completed the machine learning course from Andrew Ng on Coursera...",
      "timestamp": "2026-01-31T09:18:02.789157",
      "keywords": [
        {"id": 11, "word": "machine learning"},
        {"id": 12, "word": "course"},
        {"id": 13, "word": "neural networks"}
      ],
      "nametags": [
        {"id": 11, "word": "Andrew Ng"},
        {"id": 12, "word": "Coursera"}
      ]
    }
  ],
  "count": 1
}
```

---

#### 7. Query Assistant (Semantic Search + AI Response)
**Endpoint**: `POST /api/query`

Performs semantic search on memories and generates an AI-powered response using the most relevant memories.

**Request Body**:
```json
{
  "query": "Who is Sarah and what did we discuss?",
  "context": ""
}
```

**Response** (200 OK):
```json
{
  "query": "Who is Sarah and what did we discuss?",
  "response": "Sarah is a product manager you met at the TechCorp office in San Francisco. You discussed the Q1 roadmap with her.",
  "relevant_memories": [
    {
      "id": 1,
      "memory": "I met Sarah at the TechCorp office in San Francisco. She is a product manager and we discussed the Q1 roadmap.",
      "timestamp": "2026-01-31T09:17:51.236425",
      "similarity": 0.7441944663900857
    },
    {
      "id": 3,
      "memory": "I completed the machine learning course...",
      "timestamp": "2026-01-31T09:18:02.789157",
      "similarity": 0.5752965362888973
    }
  ],
  "category": "recall"
}
```

**How It Works**:
1. Query is converted to embeddings using Granite embeddings
2. Semantic similarity search finds top 3 relevant memories
3. Relevant memories are sent to OpenAI's gpt-4.1-mini
4. AI generates a natural language response based on the memories
5. Response includes the generated answer and similarity scores

---

### Health & Status

#### 8. Health Check
**Endpoint**: `GET /health`

Checks if the API server is running and healthy.

**Response** (200 OK):
```json
{
  "status": "healthy",
  "timestamp": "2026-01-31T09:17:44.955759"
}
```

---

#### 9. Root Endpoint
**Endpoint**: `GET /`

Returns basic API information.

**Response** (200 OK):
```json
{
  "message": "BrainFog API - AI Personal Assistant",
  "version": "0.1.0"
}
```

---

## Data Models

### MemoryCreate
Input schema for creating a memory.

```json
{
  "memory": "string (required)"
}
```

### MemoryUpdate
Input schema for updating a memory.

```json
{
  "memory": "string (required)"
}
```

### MemoryResponse
Output schema for a memory with all extracted data.

```json
{
  "id": "integer",
  "memory": "string",
  "timestamp": "string (ISO 8601)",
  "keywords": [
    {
      "id": "integer",
      "word": "string"
    }
  ],
  "nametags": [
    {
      "id": "integer",
      "word": "string"
    }
  ]
}
```

### QueryRequest
Input schema for querying the assistant.

```json
{
  "query": "string (required)",
  "context": "string (optional)"
}
```

### QueryResponse
Output schema for a query response.

```json
{
  "query": "string",
  "response": "string",
  "relevant_memories": [
    {
      "id": "integer",
      "memory": "string",
      "timestamp": "string",
      "similarity": "number (0-1)"
    }
  ],
  "category": "string"
}
```

### SearchResponse
Output schema for search results.

```json
{
  "query": "string",
  "results": [
    {
      "id": "integer",
      "memory": "string",
      "timestamp": "string",
      "keywords": [...],
      "nametags": [...]
    }
  ],
  "count": "integer"
}
```

---

## Error Handling

All errors follow standard HTTP status codes:

| Status Code | Description |
|---|---|
| 200 | Success |
| 201 | Created |
| 204 | No Content (successful deletion) |
| 400 | Bad Request (invalid input) |
| 404 | Not Found (memory doesn't exist) |
| 500 | Internal Server Error |

**Error Response Format**:
```json
{
  "detail": "Error message describing what went wrong"
}
```

---

## Technology Stack

- **Framework**: FastAPI (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **AI Models**: 
  - OpenAI gpt-4.1-mini (via Manus proxy)
  - IBM Granite embeddings (via Ollama)
- **Vector Search**: FAISS
- **API Proxy**: Manus proxy for secure OpenAI access

---

## Example Workflows

### Workflow 1: Create and Query a Memory

```bash
# 1. Create a memory
curl -X POST http://localhost:8001/api/memory \
  -H "Content-Type: application/json" \
  -d '{"memory": "I met Sarah at the TechCorp office. She is a product manager."}'

# 2. Query about Sarah
curl -X POST http://localhost:8001/api/query \
  -H "Content-Type: application/json" \
  -d '{"query": "Who is Sarah?", "context": ""}'
```

### Workflow 2: Search and Update

```bash
# 1. Search for memories about meetings
curl "http://localhost:8001/api/search?q=meeting"

# 2. Update a memory with more details
curl -X PUT http://localhost:8001/api/memory/1 \
  -H "Content-Type: application/json" \
  -d '{"memory": "I met Sarah at the TechCorp office in San Francisco. She is a product manager and we discussed the Q1 roadmap."}'
```

---

## Interactive API Testing

Visit `http://localhost:8001/docs` to access the interactive Swagger UI where you can:
- View all endpoints and their documentation
- Test endpoints directly from the browser
- See request/response examples
- Explore data models

Alternative documentation formats:
- **ReDoc**: `http://localhost:8001/redoc`
- **OpenAPI JSON**: `http://localhost:8001/openapi.json`

---

## Notes

- All timestamps are in ISO 8601 format (UTC)
- Similarity scores in query responses range from 0 to 1 (higher = more relevant)
- Keywords and nametags are automatically extracted by the AI agent - no manual input required
- The system uses Manus proxy for secure OpenAI API access without exposing API keys
- Memories are stored permanently in SQLite database
