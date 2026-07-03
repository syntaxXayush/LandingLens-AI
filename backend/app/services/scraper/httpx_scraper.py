import httpx
from bs4 import BeautifulSoup
import re
from typing import Optional
from app.services.scraper.base import PageScraper, ScrapedPage
from app.services.scraper.ssrf import validate_url_safe
from app.core.exceptions import LandingLensError

class ScraperError(LandingLensError):
    pass

class HttpxScraper(PageScraper):
    """Primary scraper using httpx and BeautifulSoup4."""
    
    def __init__(self, max_redirects: int = 5, max_size_bytes: int = 5 * 1024 * 1024):
        self.max_redirects = max_redirects
        self.max_size_bytes = max_size_bytes
        self.user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        
    async def scrape(self, url: str) -> ScrapedPage:
        current_url = url
        redirects = 0
        
        async with httpx.AsyncClient(verify=False, timeout=15.0) as client:
            while redirects <= self.max_redirects:
                await validate_url_safe(current_url)
                
                try:
                    # Stream the response to enforce size limits and avoid loading massive payloads
                    async with client.stream(
                        "GET", 
                        current_url, 
                        headers={"User-Agent": self.user_agent, "Accept": "text/html,application/xhtml+xml"}
                    ) as response:
                        
                        if 300 <= response.status_code < 400:
                            next_url = response.headers.get("location")
                            if not next_url:
                                raise ScraperError("Redirected but no Location header found.")
                            # Handle relative redirects
                            if next_url.startswith("/"):
                                from urllib.parse import urljoin
                                next_url = urljoin(current_url, next_url)
                            current_url = next_url
                            redirects += 1
                            continue
                            
                        if response.status_code != 200:
                            raise ScraperError(f"HTTP {response.status_code} returned.")
                            
                        content_type = response.headers.get("content-type", "")
                        if "text/html" not in content_type and "application/xhtml+xml" not in content_type:
                            raise ScraperError(f"Invalid content type: {content_type}")
                            
                        # Read body enforcing size limit
                        body = b""
                        async for chunk in response.aiter_bytes():
                            body += chunk
                            if len(body) > self.max_size_bytes:
                                raise ScraperError("Response body exceeded maximum allowed size.")
                                
                        html_content = body.decode(response.encoding or "utf-8", errors="replace")
                        return self._parse_html(current_url, html_content)
                        
                except httpx.RequestError as e:
                    raise ScraperError(f"Request failed: {str(e)}")
                    
        raise ScraperError("Too many redirects.")
        
    def _parse_html(self, final_url: str, html: str) -> ScrapedPage:
        soup = BeautifulSoup(html, "html.parser")
        
        # Remove noisy elements
        for element in soup(["script", "style", "noscript", "svg", "nav", "footer", "iframe"]):
            element.decompose()
            
        page = ScrapedPage(url=final_url, method_used="httpx")
        page.content_length = len(html)
        
        # Title & Meta
        if soup.title and soup.title.string:
            page.title = soup.title.string.strip()
        meta_desc = soup.find("meta", attrs={"name": "description"})
        if meta_desc and meta_desc.get("content"):
            page.meta_description = meta_desc["content"].strip()
            
        # Headings
        for h1 in soup.find_all("h1"):
            page.h1.append(h1.get_text(separator=" ", strip=True))
        for h2 in soup.find_all("h2"):
            page.h2.append(h2.get_text(separator=" ", strip=True))
        for h3 in soup.find_all("h3"):
            page.h3.append(h3.get_text(separator=" ", strip=True))
            
        # Hero text (heuristic: first section or header with big text)
        header = soup.find(["header", "section"])
        if header:
            page.hero_text = header.get_text(separator=" ", strip=True)
            
        # Links and CTAs (heuristic for CTA: buttons or links with specific classes/text)
        for a in soup.find_all("a"):
            text = a.get_text(separator=" ", strip=True)
            if not text:
                continue
            href = a.get("href", "")
            page.links.append(f"{text} ({href})")
            
            # Simple CTA heuristic
            classes = " ".join(a.get("class", [])).lower()
            if "btn" in classes or "button" in classes or "cta" in classes:
                page.cta_texts.append(text)
                
        for button in soup.find_all("button"):
            text = button.get_text(separator=" ", strip=True)
            if text:
                page.cta_texts.append(text)
                
        # Pricing, testimonials, trust signals (heuristic based on text or classes)
        # For simplicity we extract meaningful paragraphs and let LLM parse if heuristic fails.
        for p in soup.find_all("p"):
            text = p.get_text(separator=" ", strip=True)
            if len(text) > 20:
                page.body_paragraphs.append(text)
                
        # Image alt texts
        for img in soup.find_all("img"):
            alt = img.get("alt")
            if alt:
                page.image_alt_texts.append(alt.strip())
                
        # Check if client rendered (low text density or specific SPA mounting points)
        if len(page.body_paragraphs) < 2 and (soup.find(id="root") or soup.find(id="app")):
            page.is_client_rendered = True
            
        return page
