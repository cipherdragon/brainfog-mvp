# BrainFog - AI Personal Assistant

BrainFog is an AI-powered personal assistant that acts as a second brain, helping you store and recall information through natural language interactions.

## Project Structure

This is a mono-repo containing both backend and frontend components:

- **brainfog-server**: Python FastAPI backend with SQLite database
- **brainfog-web**: Next.js frontend application

## Features

- **Natural Language Memorization**: Store memories without strict syntax
- **Smart Recall**: Ask questions naturally and get context-aware answers
- **Semantic Search**: Find relevant memories using vector embeddings
- **Multi-agent System**: Intelligent request categorization and processing
- **Local-First**: SQLite database with FAISS vector search

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- OpenAI API Key
- IBM Granite Embedding Model (optional, for semantic search)

### Backend Setup

```bash
cd brainfog-server
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python -m uvicorn main:app --reload
```

### Frontend Setup

```bash
cd brainfog-web
npm install
npm run dev
```

## API Endpoints

### Memory Management
- `POST /api/memory` - Create a new memory
- `GET /api/memory` - List all memories
- `GET /api/memory/{id}` - Get a specific memory
- `PUT /api/memory/{id}` - Update a memory
- `DELETE /api/memory/{id}` - Delete a memory

### Query & Search
- `POST /api/query` - Send a query to the AI assistant
- `GET /api/search` - Search memories by keywords

## License

MIT
