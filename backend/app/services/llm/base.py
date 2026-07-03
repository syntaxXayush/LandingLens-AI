import json
import structlog
from typing import Optional
from pydantic import ValidationError
from abc import ABC, abstractmethod
from app.core.exceptions import LandingLensError
from app.schemas.analysis import LLMAnalysisResult
from app.prompts.system_prompt import SYSTEM_PROMPT
from app.prompts.analysis_prompt import build_analysis_prompt
from app.prompts.repair_prompt import build_repair_prompt
from app.services.image_validator import AdImageInput

logger = structlog.get_logger(__name__)

class LLMResponseValidationError(Exception):
    """Raised when the LLM response cannot be parsed or fails schema validation."""
    pass

class LLMProviderError(LandingLensError):
    pass

class LLMProvider(ABC):
    """Base class for all LLM providers (OpenAI, Gemini, etc.)."""
    
    @abstractmethod
    async def _generate_structured_json(self, system_prompt: str, user_prompt: str, screenshot: Optional[AdImageInput] = None) -> str:
        """
        Subclasses must implement this.
        It should return the raw JSON string from the model.
        """
        pass
        
    async def analyze(
        self, 
        ad_type: str, 
        ad_copy: Optional[str], 
        scraped_data: dict, 
        screenshot: Optional[AdImageInput] = None
    ) -> LLMAnalysisResult:
        """
        Main orchestration loop for a single LLM analysis.
        Handles prompt building, generation, parsing, validation, and 1 retry.
        """
        prompt = build_analysis_prompt(
            ad_type=ad_type,
            ad_copy=ad_copy,
            scraped_data=scraped_data,
            has_screenshot=bool(screenshot)
        )
        
        # Initial call
        raw_response = await self._generate_structured_json(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=prompt,
            screenshot=screenshot
        )
        
        # Validation
        try:
            return self._parse_and_validate(raw_response)
        except (ValidationError, ValueError) as e:
            logger.warning("llm.validation.failed", error=str(e), action="retrying_repair")
            
            # Repair attempt
            repair_prompt = build_repair_prompt(
                invalid_json=raw_response,
                validation_error=str(e)
            )
            
            repaired_response = await self._generate_structured_json(
                system_prompt=SYSTEM_PROMPT,
                user_prompt=repair_prompt,
                screenshot=None  # Don't need to resend the image for JSON syntax repair
            )
            
            try:
                return self._parse_and_validate(repaired_response)
            except (ValidationError, ValueError) as e2:
                logger.error("llm.repair.failed", error=str(e2))
                raise LLMResponseValidationError("Failed to generate valid structured output after repair.")
                
    def _parse_and_validate(self, raw_json: str) -> LLMAnalysisResult:
        """Parses JSON and validates against the LLMAnalysisResult schema."""
        # Clean up markdown formatting if the LLM returned it
        cleaned = raw_json.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        if cleaned.startswith("```"):
            cleaned = cleaned[3:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        cleaned = cleaned.strip()
        
        try:
            data = json.loads(cleaned)
            return LLMAnalysisResult.model_validate(data)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON format: {str(e)}")
