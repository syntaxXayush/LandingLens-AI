from playwright.async_api import async_playwright
from typing import Optional
from bs4 import BeautifulSoup
from app.services.scraper.base import PageScraper, ScrapedPage
from app.services.scraper.ssrf import validate_url_safe
from app.services.scraper.httpx_scraper import ScraperError
import structlog

logger = structlog.get_logger(__name__)

class BrowserManager:
    """Manages a single browser instance lifecycle."""
    _playwright = None
    _browser = None
    
    @classmethod
    async def get_browser(cls):
        if cls._browser is None:
            cls._playwright = await async_playwright().start()
            cls._browser = await cls._playwright.chromium.launch(headless=True)
        return cls._browser
        
    @classmethod
    async def close(cls):
        if cls._browser:
            await cls._browser.close()
            cls._browser = None
        if cls._playwright:
            await cls._playwright.stop()
            cls._playwright = None

class PlaywrightScraper(PageScraper):
    """Fallback scraper using Playwright for JS-rendered apps."""
    
    def __init__(self, timeout_ms: int = 15000):
        self.timeout_ms = timeout_ms
        
    async def scrape(self, url: str) -> ScrapedPage:
        # Prevent SSRF on initial navigation
        await validate_url_safe(url)
        
        browser = await BrowserManager.get_browser()
        context = await browser.new_context()
        page = await context.new_page()
        
        try:
            # Note: Playwright doesn't easily expose IP resolution for every redirect natively 
            # in a way that blocks SSRF reliably without deep request interception.
            # We intercept requests to enforce SSRF checks on main navigations.
            async def route_handler(route, request):
                if request.resource_type == "document":
                    try:
                        await validate_url_safe(request.url)
                        await route.continue_()
                    except Exception as e:
                        logger.warning("playwright.ssrf.blocked", url=request.url, error=str(e))
                        await route.abort("blockedbyclient")
                else:
                    await route.continue_()
                    
            await page.route("**/*", route_handler)
            
            response = await page.goto(url, timeout=self.timeout_ms, wait_until="networkidle")
            if not response:
                raise ScraperError("Failed to load page.")
                
            if not (200 <= response.status < 400):
                raise ScraperError(f"HTTP {response.status} returned.")
                
            html = await page.content()
            final_url = page.url
            
            # Use same parser as HttpxScraper for consistency
            from app.services.scraper.httpx_scraper import HttpxScraper
            parsed = HttpxScraper()._parse_html(final_url, html)
            parsed.method_used = "playwright"
            parsed.is_client_rendered = True
            return parsed
            
        except Exception as e:
            raise ScraperError(f"Playwright execution failed: {str(e)}")
        finally:
            await page.close()
            await context.close()
