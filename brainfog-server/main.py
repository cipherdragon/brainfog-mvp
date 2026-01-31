from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from app.config import Config
from app.database import init_db, get_db
from app.schemas import (
    MemoryCreate, MemoryUpdate, MemoryResponse,
    QueryRequest, QueryResponse,
    SearchRequest, SearchResponse
)
from app.services import MemoryService, QueryService

# Initialize configuration
config = Config()

# Initialize FastAPI app
app = FastAPI(
    title="BrainFog API",
    description="AI Personal Assistant API for managing thoughts and memories",
    version="0.1.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    """Initialize database on application startup."""
    init_db()


# ============================================================================
# Memory Management Endpoints
# ============================================================================

@app.post(f"{config.API_PREFIX}/memory", response_model=MemoryResponse, status_code=status.HTTP_201_CREATED)
def create_memory(
    memory: MemoryCreate,
    db: Session = Depends(get_db)
) -> MemoryResponse:
    """
    Create a new memory.
    
    The backend automatically extracts keywords and nametags from the memory text
    using an AI agent. No need to provide keywords or nametags manually.
    """
    service = MemoryService(db)
    created_memory = service.create_memory(memory_text=memory.memory)
    return MemoryResponse.from_orm(created_memory)


@app.get(f"{config.API_PREFIX}/memory", response_model=List[MemoryResponse])
def list_memories(
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db)
) -> List[MemoryResponse]:
    """List all memories with pagination."""
    service = MemoryService(db)
    memories = service.list_memories(limit=limit, offset=offset)
    return [MemoryResponse.from_orm(m) for m in memories]


@app.get(f"{config.API_PREFIX}/memory/{{memory_id}}", response_model=MemoryResponse)
def get_memory(
    memory_id: int,
    db: Session = Depends(get_db)
) -> MemoryResponse:
    """Get a specific memory by ID."""
    service = MemoryService(db)
    memory = service.get_memory(memory_id)
    
    if not memory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Memory with ID {memory_id} not found"
        )
    
    return MemoryResponse.from_orm(memory)


@app.put(f"{config.API_PREFIX}/memory/{{memory_id}}", response_model=MemoryResponse)
def update_memory(
    memory_id: int,
    memory_update: MemoryUpdate,
    db: Session = Depends(get_db)
) -> MemoryResponse:
    """
    Update an existing memory.
    
    The backend automatically extracts keywords and nametags from the updated memory text
    using an AI agent.
    """
    service = MemoryService(db)
    updated_memory = service.update_memory(
        memory_id=memory_id,
        memory_text=memory_update.memory
    )
    
    if not updated_memory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Memory with ID {memory_id} not found"
        )
    
    return MemoryResponse.from_orm(updated_memory)


@app.delete(f"{config.API_PREFIX}/memory/{{memory_id}}", status_code=status.HTTP_204_NO_CONTENT)
def delete_memory(
    memory_id: int,
    db: Session = Depends(get_db)
):
    """Delete a memory."""
    service = MemoryService(db)
    deleted = service.delete_memory(memory_id)
    
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Memory with ID {memory_id} not found"
        )


# ============================================================================
# Search Endpoints
# ============================================================================

@app.post(f"{config.API_PREFIX}/search", response_model=SearchResponse)
def search_memories(
    search: SearchRequest,
    db: Session = Depends(get_db)
) -> SearchResponse:
    """Search memories by keywords or text content."""
    service = MemoryService(db)
    results = service.search_memories(search.query, limit=search.limit)
    
    return SearchResponse(
        query=search.query,
        results=[MemoryResponse.from_orm(m) for m in results],
        count=len(results)
    )


@app.get(f"{config.API_PREFIX}/search", response_model=SearchResponse)
def search_memories_get(
    q: str,
    limit: int = 10,
    db: Session = Depends(get_db)
) -> SearchResponse:
    """Search memories by query string (GET endpoint)."""
    service = MemoryService(db)
    results = service.search_memories(q, limit=limit)
    
    return SearchResponse(
        query=q,
        results=[MemoryResponse.from_orm(m) for m in results],
        count=len(results)
    )


# ============================================================================
# Query Endpoints
# ============================================================================

@app.post(f"{config.API_PREFIX}/query", response_model=QueryResponse)
def query_assistant(
    query: QueryRequest,
    db: Session = Depends(get_db)
) -> QueryResponse:
    """Send a query to the AI assistant."""
    service = QueryService(db)
    result = service.process_query(query.query, query.context)
    
    return QueryResponse(**result)


# ============================================================================
# Health Check Endpoints
# ============================================================================

@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/")
def root():
    """Root endpoint with API information."""
    return {
        "name": "BrainFog API",
        "version": "0.1.0",
        "description": "AI Personal Assistant API for managing thoughts and memories",
        "docs": "/docs",
        "api_prefix": config.API_PREFIX
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=config.DEBUG
    )
