from sqlalchemy.orm import Session
from typing import Optional, List, Dict, Any
from langchain_openai import ChatOpenAI
from app.config import Config
from app.repositories import MemoryRepository
from app.models.embeddings import GraniteEmbeddings
import os


class QueryService:
    """Service for handling AI queries and interactions with semantic search."""
    
    def __init__(self, session: Session):
        self.session = session
        self.memory_repo = MemoryRepository(session)
        self.config = Config()
        self._initialize_model()
        self._initialize_embeddings()
    
    def _initialize_model(self):
        """Initialize the LLM model."""
        if not os.environ.get("OPENAI_API_KEY"):
            if self.config.OPENAI_API_KEY:
                os.environ["OPENAI_API_KEY"] = self.config.OPENAI_API_KEY
        
        try:
            self.model = ChatOpenAI(
                model="gpt-4.1-mini",
                temperature=0.0,
                max_tokens=None,
                timeout=None,
                max_retries=2,
            )
        except Exception as e:
            print(f"Warning: Could not initialize LLM model: {e}")
            self.model = None
    
    def _initialize_embeddings(self):
        """Initialize the embedding model."""
        try:
            self.embeddings = GraniteEmbeddings(
                model_name="granite-embedding:30m",
                ollama_base_url="http://localhost:11434"
            )
        except Exception as e:
            print(f"Warning: Could not initialize embeddings model: {e}")
            self.embeddings = None
    
    def _search_memories_by_embedding(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Search memories using semantic embeddings."""
        if not self.embeddings:
            return []
        
        try:
            # Get all memories
            all_memories = self.memory_repo.get_all(limit=1000)
            if not all_memories:
                return []
            
            # Embed the query
            query_embedding = self.embeddings.embed_query(query)
            
            # Embed all memory texts
            memory_texts = [mem.memory for mem in all_memories]
            memory_embeddings = self.embeddings.embed_documents(memory_texts)
            
            # Calculate similarity scores (cosine similarity)
            import numpy as np
            query_vec = np.array(query_embedding)
            similarities = []
            
            for i, mem_embedding in enumerate(memory_embeddings):
                mem_vec = np.array(mem_embedding)
                # Cosine similarity
                similarity = np.dot(query_vec, mem_vec) / (
                    np.linalg.norm(query_vec) * np.linalg.norm(mem_vec) + 1e-10
                )
                similarities.append((i, similarity))
            
            # Sort by similarity and get top results
            similarities.sort(key=lambda x: x[1], reverse=True)
            top_indices = [idx for idx, _ in similarities[:limit]]
            
            return [
                {
                    "id": all_memories[idx].id,
                    "memory": all_memories[idx].memory,
                    "timestamp": all_memories[idx].timestamp.isoformat(),
                    "similarity": similarities[top_indices.index(idx)][1]
                }
                for idx in top_indices
            ]
        except Exception as e:
            print(f"Error in semantic search: {e}")
            return []
    
    def process_query(self, query: str, context: Optional[str] = None) -> Dict[str, Any]:
        """
        Process a user query and return a response using semantic search.
        """
        if not self.model:
            return {
                "query": query,
                "response": "AI model not initialized. Please check your OpenAI API key.",
                "relevant_memories": [],
                "category": "error"
            }
        
        # Search for relevant memories using embeddings
        relevant_memories_data = self._search_memories_by_embedding(query, limit=5)
        
        # Build context from relevant memories
        memory_context = ""
        if relevant_memories_data:
            memory_context = "\n\nRelevant memories from your notes:\n"
            for mem in relevant_memories_data:
                memory_context += f"- {mem['memory']}\n"
        
        # Build the prompt
        system_prompt = """You are a helpful AI personal assistant that helps users manage their thoughts and memories.
You have access to the user's stored memories and should use them to provide context-aware responses.
Be concise, helpful, and reference the user's memories when relevant."""
        
        user_prompt = f"{query}"
        if context:
            user_prompt += f"\n\nAdditional context: {context}"
        if memory_context:
            user_prompt += memory_context
        
        try:
            # Get response from model
            response = self.model.invoke(user_prompt)
            response_text = response.content if hasattr(response, 'content') else str(response)
            
            return {
                "query": query,
                "response": response_text,
                "relevant_memories": relevant_memories_data,
                "category": "recall"
            }
        except Exception as e:
            return {
                "query": query,
                "response": f"Error processing query: {str(e)}",
                "relevant_memories": [],
                "category": "error"
            }
