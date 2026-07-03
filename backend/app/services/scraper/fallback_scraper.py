import structlog
from app.services.scraper.base import PageScraper, ScrapedPage
from app.services.scraper.httpx_scraper import HttpxScraper
from app.services.scraper.playwright_scraper import PlaywrightScraper

logger = structlog.get_logger(__name__)

class FallbackScraper(PageScraper):
    """Orchestrator that attempts httpx first, falling back to Playwright if needed."""
    
    def __init__(self, min_content_length: int = 500, min_paragraphs: int = 2):
        self.httpx_scraper = HttpxScraper()
        self.playwright_scraper = PlaywrightScraper()
        self.min_content_length = min_content_length
        self.min_paragraphs = min_paragraphs
        
    async def scrape(self, url: str) -> ScrapedPage:
        try:
            page = await self.httpx_scraper.scrape(url)
            
            # Check fallback conditions
            needs_fallback = False
            fallback_reason = ""
            
            if page.is_client_rendered:
                needs_fallback = True
                fallback_reason = "Client-rendered SPA detected"
            elif page.content_length < self.min_content_length:
                needs_fallback = True
                fallback_reason = "Content length below threshold"
            elif len(page.body_paragraphs) < self.min_paragraphs:
                needs_fallback = True
                fallback_reason = "Low paragraph count"
                
            if needs_fallback:
                logger.info("scraper.fallback.triggered", url=url, reason=fallback_reason)
                return await self.playwright_scraper.scrape(url)
                
            return page
            
        except Exception as e:
            logger.warning("scraper.httpx.failed", url=url, error=str(e))
            # If httpx totally failed, fallback to Playwright
            return await self.playwright_scraper.scrape(url)
