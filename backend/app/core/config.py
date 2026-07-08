from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./landinglens.db"
    CORS_ORIGINS: List[str] = ["http://localhost:3000"]
    LOG_LEVEL: str = "INFO"
    OPENAI_API_KEY: str = ""
    GEMINI_API_KEY: str = ""
    MAX_REQUEST_SIZE_MB: int = 10
    SCRAPER_TIMEOUT_S: int = 30
    LLM_TIMEOUT_S: int = 60
    LLM_PROVIDER: str = "openai"
    GEMINI_MODEL: str = "gemini-2.5-flash"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
