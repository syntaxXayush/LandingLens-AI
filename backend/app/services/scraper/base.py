from typing import Optional
from pydantic import BaseModel, Field

class ScrapedPage(BaseModel):
    """Structured data extracted from the landing page."""
    url: str
    title: Optional[str] = None
    meta_description: Optional[str] = None
    h1: list[str] = Field(default_factory=list)
    h2: list[str] = Field(default_factory=list)
    h3: list[str] = Field(default_factory=list)
    hero_text: Optional[str] = None
    cta_texts: list[str] = Field(default_factory=list)
    links: list[str] = Field(default_factory=list)
    pricing_text: list[str] = Field(default_factory=list)
    testimonials: list[str] = Field(default_factory=list)
    trust_signals: list[str] = Field(default_factory=list)
    faq_content: list[str] = Field(default_factory=list)
    form_labels: list[str] = Field(default_factory=list)
    image_alt_texts: list[str] = Field(default_factory=list)
    body_paragraphs: list[str] = Field(default_factory=list)
    
    # Internal metadata
    method_used: str = "httpx"
    content_length: int = 0
    is_client_rendered: bool = False

class PageScraper:
    """Abstract base class for landing page scrapers."""
    
    async def scrape(self, url: str) -> ScrapedPage:
        raise NotImplementedError
