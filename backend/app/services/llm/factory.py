import os
from .base import LLMProvider
from .openai_provider import OpenAIProvider
from .gemini_provider import GeminiProvider

def get_llm_provider() -> LLMProvider:
    """Factory to get the configured LLM provider."""
    provider = os.getenv("LLM_PROVIDER", "openai").lower()
    
    if provider == "gemini":
        return GeminiProvider()
    
    return OpenAIProvider()
