from .base import LLMProvider
from .openai_provider import OpenAIProvider
from .gemini_provider import GeminiProvider
from app.core.config import settings

def get_llm_provider() -> LLMProvider:
    """Factory to get the configured LLM provider."""
    provider = settings.LLM_PROVIDER.lower()
    
    if provider == "gemini":
        return GeminiProvider()
    
    return OpenAIProvider()
