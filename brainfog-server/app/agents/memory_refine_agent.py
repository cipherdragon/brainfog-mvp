import json
from typing import Optional
from langchain_openai import ChatOpenAI
from app.schemas.refined_memory import RefinedMemory
from app.prompts.memory_refine_prompt import MemoryRefinePrompt


class MemoryRefineAgent:
    """Agent for refining raw user notes into structured memory objects."""
    
    def __init__(self, model: Optional[ChatOpenAI] = None):
        """
        Initialize the MemoryRefineAgent.
        
        Args:
            model: ChatOpenAI model instance. If None, creates a new one.
        """
        if model is None:
            self.model = ChatOpenAI(
                model="gpt-4.1-mini",
                temperature=0.0,
                max_tokens=None,
                timeout=None,
                max_retries=2,
                # Use Manus proxy (default OPENAI_BASE_URL from environment)
            )
        else:
            self.model = model
        
        self.prompt = MemoryRefinePrompt().get_prompt()
    
    def invoke(self, content: str) -> RefinedMemory:
        """
        Process raw user input and extract structured memory components.
        
        Args:
            content: Raw user input/note
            
        Returns:
            RefinedMemory object with nametags, keywords, and refined memory text
            
        Raises:
            Exception: If the AI agent fails to process the input or parse the response
        """
        # Create the full prompt with the user input
        full_prompt = f"{self.prompt}\n\n# USER INPUT\n{content}"
        
        # Call the model - let exceptions propagate, no fallback
        response = self.model.invoke(full_prompt)
        response_text = response.content if hasattr(response, 'content') else str(response)
        
        # Parse the JSON response
        try:
            # First try direct JSON parsing
            refined_data = json.loads(response_text)
        except json.JSONDecodeError:
            # If that fails, try to extract JSON from the response
            import re
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                refined_data = json.loads(json_match.group())
            else:
                raise ValueError(f"Could not parse JSON from response: {response_text}")
        
        # Validate and create RefinedMemory object
        refined_memory = RefinedMemory(**refined_data)
        
        # Validate that keywords is not empty - this is mandatory
        if not refined_memory.keywords or len(refined_memory.keywords) == 0:
            raise ValueError("Keywords cannot be empty. The AI agent must generate at least one keyword.")
        
        return refined_memory
