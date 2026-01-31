from sqlalchemy.orm import Session
from typing import Optional, List, Dict, Any
from langchain_openai import ChatOpenAI
from app.config import Config
from app.repositories import MemoryRepository
import os


class QueryService:
    """Service for handling AI queries and interactions."""
    
    def __init__(self, session: Session):
        self.session = session
        self.memory_repo = MemoryRepository(session)
        self.config = Config()
        self._initialize_model()
    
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
    
    def process_query(self, query: str, context: Optional[str] = None) -> Dict[str, Any]:
        """
        Process a user query and return a response.
        
        This is a simplified implementation. In production, this would use
        the multi-agent system from BrainFogCLI.
        """
        if not self.model:
            return {
                "query": query,
                "response": "AI model not initialized. Please check your OpenAI API key.",
                "relevant_memories": [],
                "category": "error"
            }
        
        # Search for relevant memories
        relevant_memories = self.memory_repo.search(query, limit=5)
        
        # Build context from relevant memories
        memory_context = ""
        if relevant_memories:
            memory_context = "\n\nRelevant memories:\n"
            for mem in relevant_memories:
                memory_context += f"- {mem.memory}\n"
        
        # Build the prompt
        system_prompt = """You are a helpful AI personal assistant that helps users manage their thoughts and memories.
You have access to the user's stored memories and should use them to provide context-aware responses.
Be concise and helpful."""
        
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
                "relevant_memories": [
                    {
                        "id": mem.id,
                        "memory": mem.memory,
                        "timestamp": mem.timestamp.isoformat()
                    }
                    for mem in relevant_memories
                ],
                "category": "recall"
            }
        except Exception as e:
            return {
                "query": query,
                "response": f"Error processing query: {str(e)}",
                "relevant_memories": [],
                "category": "error"
            }
    
    def categorize_request(self, user_input: str) -> Dict[str, str]:
        """
        Categorize a user request as either 'memorize' or 'recall'.
        
        This is a simplified implementation. In production, this would use
        the RequestCategorizationAgent from BrainFogCLI.
        """
        if not self.model:
            return {"category": "unknown", "content": user_input}
        
        system_prompt = """You are a request categorizer. Determine if the user input is:
1. 'memorize' - if the user is trying to store/remember something
2. 'recall' - if the user is trying to retrieve/ask about something
3. 'invalid' - if the request is unclear or invalid

Respond with only the category name."""
        
        try:
            response = self.model.invoke(system_prompt + "\n\n" + user_input)
            category = response.content.strip().lower() if hasattr(response, 'content') else "unknown"
            
            # Validate category
            if category not in ["memorize", "recall", "invalid"]:
                category = "unknown"
            
            return {"category": category, "content": user_input}
        except Exception as e:
            return {"category": "error", "content": str(e)}
