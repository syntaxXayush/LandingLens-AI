from playwright.sync_api import sync_playwright
from typing import Optional
from bs4 import BeautifulSoup
from app.services.scraper.base import PageScraper, ScrapedPage
from app.services.scraper.ssrf import is_ip_allowed
from app.services.scraper.httpx_scraper import ScraperError, HttpxScraper
import structlog
import asyncio
import urllib.parse
import socket
import ipaddress

logger = structlog.get_logger(__name__)

def validate_url_safe_sync(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https"):
        raise ScraperError("Only HTTP and HTTPS URLs are allowed.")
    hostname = parsed.hostname
    if not hostname:
        raise ScraperError("Invalid URL hostname.")
    try:
        ipaddress.ip_address(hostname)
        if not is_ip_allowed(hostname):
            raise ScraperError(f"IP address {hostname} is forbidden.")
        return url
    except ValueError:
        pass
    try:
        addr_info = socket.getaddrinfo(hostname, None, proto=socket.IPPROTO_TCP)
    except socket.gaierror:
        raise ScraperError(f"Could not resolve hostname: {hostname}")
    for info in addr_info:
        ip = info[4][0]
        if not is_ip_allowed(ip):
            raise ScraperError(f"Hostname {hostname} resolves to forbidden IP: {ip}")
    return url

class PlaywrightScraper(PageScraper):
    """Fallback scraper using Playwright for JS-rendered apps (Runs in a thread to avoid async loop issues)."""
    
    def __init__(self, timeout_ms: int = 15000):
        self.timeout_ms = timeout_ms
        
    def _scrape_sync(self, url: str) -> ScrapedPage:
        validate_url_safe_sync(url)
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()
            
            try:
                def route_handler(route):
                    if route.request.resource_type == "document":
                        try:
                            validate_url_safe_sync(route.request.url)
                            route.continue_()
                        except Exception as e:
                            logger.warning("playwright.ssrf.blocked", url=route.request.url, error=str(e))
                            route.abort("blockedbyclient")
                    else:
                        route.continue_()
                        
                page.route("**/*", route_handler)
                
                response = page.goto(url, timeout=30000, wait_until="domcontentloaded")
                if not response:
                    raise ScraperError("Failed to load page.")
                    
                if not (200 <= response.status < 400):
                    raise ScraperError(f"HTTP {response.status} returned.")
                    
                html = page.content()
                final_url = page.url
                
                parsed = HttpxScraper()._parse_html(final_url, html)
                parsed.method_used = "playwright"
                parsed.is_client_rendered = True
                return parsed
                
            except Exception as e:
                raise ScraperError(f"Playwright execution failed: {str(e)}")
            finally:
                page.close()
                context.close()
                browser.close()

    async def scrape(self, url: str) -> ScrapedPage:
        return await asyncio.to_thread(self._scrape_sync, url)
