import os
from typing import Optional
from google import genai
from google.genai import types
import structlog
from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception_type
from app.services.llm.base import LLMProvider, LLMProviderError
from app.services.image_validator import AdImageInput

from app.core.config import settings

logger = structlog.get_logger(__name__)

class GeminiProvider(LLMProvider):
    """Google Gemini SDK implementation of the LLM provider."""
    
    def __init__(self):
        api_key = settings.GEMINI_API_KEY or "mock-key"
        self.client = genai.Client(api_key=api_key)
        self.model = settings.GEMINI_MODEL

    @retry(
        wait=wait_exponential(multiplier=1, min=2, max=10),
        stop=stop_after_attempt(3),
        retry=retry_if_exception_type(Exception),
        reraise=True
    )
    async def _generate_structured_json(
        self,
        system_prompt: str,
        user_prompt: str,
        screenshot: Optional[AdImageInput] = None
    ) -> str:
        contents = []

        if screenshot:
            # Pass real image bytes + real mime type directly — no base64 round-trip needed
            contents.append(
                types.Part.from_bytes(
                    data=screenshot.content,
                    mime_type=screenshot.mime_type
                )
            )

        contents.append(user_prompt)
        
        config = types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.2,
            response_mime_type="application/json"
        )
        
        try:
            response = await self.client.aio.models.generate_content(
                model=self.model,
                contents=contents,
                config=config
            )
            return response.text
        except Exception as e:
            logger.error("gemini.request.failed", error=str(e))
            raise LLMProviderError(f"Gemini API error: {str(e)}")
