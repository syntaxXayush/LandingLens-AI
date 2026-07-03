import os
import base64
from typing import Optional
from openai import AsyncOpenAI, AsyncAzureOpenAI
import openai
import structlog
from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception_type
from app.services.llm.base import LLMProvider, LLMProviderError
from app.services.image_validator import AdImageInput

logger = structlog.get_logger(__name__)

class OpenAIProvider(LLMProvider):
    """OpenAI SDK implementation of the LLM provider."""
    
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY", "mock-key")
        
        # Support Azure OpenAI if configured
        if os.getenv("AZURE_OPENAI_ENDPOINT"):
            self.client = AsyncAzureOpenAI(
                api_key=api_key,
                azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
                api_version=os.getenv("OPENAI_API_VERSION", "2024-02-15-preview")
            )
        else:
            self.client = AsyncOpenAI(api_key=api_key)
            
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o")

    @retry(
        wait=wait_exponential(multiplier=1, min=2, max=10),
        stop=stop_after_attempt(3),
        retry=retry_if_exception_type((
            openai.APIConnectionError,
            openai.RateLimitError,
            openai.InternalServerError,
        )),
        reraise=True
    )
    async def _generate_structured_json(
        self,
        system_prompt: str,
        user_prompt: str,
        screenshot: Optional[AdImageInput] = None
    ) -> str:
        messages = [
            {"role": "system", "content": system_prompt}
        ]
        
        if screenshot:
            # Multimodal: image first, then text
            b64_img = base64.b64encode(screenshot.content).decode("utf-8")
            user_content = [
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:{screenshot.mime_type};base64,{b64_img}",
                        "detail": "high"
                    }
                },
                {"type": "text", "text": user_prompt}
            ]
            messages.append({"role": "user", "content": user_content})
        else:
            messages.append({"role": "user", "content": user_prompt})
            
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                response_format={"type": "json_object"},
                temperature=0.2,
                timeout=60.0
            )
            return response.choices[0].message.content
        except (openai.APIConnectionError, openai.RateLimitError, openai.InternalServerError):
            raise  # Let tenacity handle these
        except Exception as e:
            logger.error("openai.request.failed", error=str(e))
            raise LLMProviderError(f"OpenAI API error: {str(e)}")
