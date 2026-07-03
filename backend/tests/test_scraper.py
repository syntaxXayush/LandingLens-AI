"""
Comprehensive Scraper tests.
Covers: normal HTML extraction, non-HTML rejection, oversized response,
        empty page fallback, low-content fallback, SPA fallback,
        Playwright failure cleanup, timeout handling.
"""
import pytest
from unittest.mock import patch, AsyncMock, MagicMock
from app.services.scraper.httpx_scraper import HttpxScraper, ScraperError
from app.services.scraper.fallback_scraper import FallbackScraper
from app.services.scraper.base import ScrapedPage

# ── HTML Extraction ─────────────────────────────────────────────────────

class TestHttpxScraperExtraction:
    def setup_method(self):
        self.scraper = HttpxScraper()

    def test_normal_html_extraction(self):
        html = '''
        <html>
          <head>
            <title>Acme CRM — Free Trial</title>
            <meta name="description" content="Try Acme CRM for free.">
          </head>
          <body>
            <h1>Close More Deals</h1>
            <h2>Trusted by 5,000+ sales teams</h2>
            <p>Acme CRM helps you automate follow-ups and close deals faster.</p>
            <p>Thousands of teams trust us to grow revenue every month.</p>
            <a href="/signup" class="btn-cta">Start Free Trial</a>
          </body>
        </html>
        '''
        page = self.scraper._parse_html("https://acme.com", html)

        assert page.title == "Acme CRM — Free Trial"
        assert page.meta_description == "Try Acme CRM for free."
        assert "Close More Deals" in page.h1
        assert "Trusted by 5,000+ sales teams" in page.h2
        assert "Start Free Trial" in page.cta_texts
        assert any("Acme CRM helps you automate" in p for p in page.body_paragraphs)
        assert page.method_used == "httpx"
        assert not page.is_client_rendered

    def test_spa_detection_marks_client_rendered(self):
        html = '''<html><body><div id="root"></div></body></html>'''
        page = self.scraper._parse_html("https://spa-app.com", html)
        assert page.is_client_rendered is True

    def test_empty_page_has_no_paragraphs(self):
        html = '''<html><body></body></html>'''
        page = self.scraper._parse_html("https://empty.com", html)
        assert page.body_paragraphs == []

    def test_scripts_and_styles_are_stripped(self):
        html = '''
        <html><body>
          <script>alert("xss")</script>
          <style>body { color: red }</style>
          <p>Clean content here that is long enough.</p>
        </body></html>
        '''
        page = self.scraper._parse_html("https://example.com", html)
        full_text = " ".join(page.body_paragraphs)
        assert "alert" not in full_text
        assert "color" not in full_text
        assert "Clean content here" in full_text


@pytest.mark.asyncio
async def test_non_html_content_rejected():
    """HttpxScraper must reject responses that are not HTML."""
    scraper = HttpxScraper()

    mock_response = AsyncMock()
    mock_response.status_code = 200
    mock_response.headers = {"content-type": "application/json"}
    mock_response.__aenter__ = AsyncMock(return_value=mock_response)
    mock_response.__aexit__ = AsyncMock(return_value=False)

    with patch("httpx.AsyncClient.stream", return_value=mock_response):
        with patch("app.services.scraper.httpx_scraper.validate_url_safe", new_callable=AsyncMock):
            with pytest.raises(ScraperError, match="Invalid content type"):
                await scraper.scrape("https://api.example.com/data.json")


@pytest.mark.asyncio
async def test_oversized_response_rejected():
    """HttpxScraper must stop reading when response exceeds max_size_bytes."""
    scraper = HttpxScraper(max_size_bytes=100)

    big_chunk = b"A" * 200

    async def fake_aiter_bytes():
        yield big_chunk

    mock_response = AsyncMock()
    mock_response.status_code = 200
    mock_response.headers = {"content-type": "text/html"}
    mock_response.aiter_bytes = fake_aiter_bytes
    mock_response.__aenter__ = AsyncMock(return_value=mock_response)
    mock_response.__aexit__ = AsyncMock(return_value=False)

    with patch("httpx.AsyncClient.stream", return_value=mock_response):
        with patch("app.services.scraper.httpx_scraper.validate_url_safe", new_callable=AsyncMock):
            with pytest.raises(ScraperError, match="maximum allowed size"):
                await scraper.scrape("https://huge-page.com")


@pytest.mark.asyncio
async def test_timeout_raises_scraper_error():
    """Network timeout must surface as ScraperError."""
    import httpx
    scraper = HttpxScraper()

    mock_response = AsyncMock()
    mock_response.__aenter__ = AsyncMock(side_effect=httpx.TimeoutException("timed out"))
    mock_response.__aexit__ = AsyncMock(return_value=False)

    with patch("httpx.AsyncClient.stream", return_value=mock_response):
        with patch("app.services.scraper.httpx_scraper.validate_url_safe", new_callable=AsyncMock):
            with pytest.raises(ScraperError, match="Request failed"):
                await scraper.scrape("https://slow-site.com")


# ── FallbackScraper ─────────────────────────────────────────────────────

@pytest.mark.asyncio
async def test_fallback_triggers_on_low_content():
    fallback = FallbackScraper(min_paragraphs=3)

    httpx_result = ScrapedPage(url="https://spa.com", body_paragraphs=["Only one para"], content_length=200)
    playwright_result = ScrapedPage(url="https://spa.com", body_paragraphs=["Para 1", "Para 2", "Para 3"], method_used="playwright")

    with patch.object(fallback.httpx_scraper, "scrape", new_callable=AsyncMock, return_value=httpx_result):
        with patch.object(fallback.playwright_scraper, "scrape", new_callable=AsyncMock, return_value=playwright_result) as mock_pw:
            result = await fallback.scrape("https://spa.com")
            mock_pw.assert_called_once()
            assert result.method_used == "playwright"


@pytest.mark.asyncio
async def test_fallback_triggers_on_spa_detection():
    fallback = FallbackScraper()

    spa_page = ScrapedPage(url="https://react-app.com", is_client_rendered=True, body_paragraphs=[])
    playwright_result = ScrapedPage(url="https://react-app.com", body_paragraphs=["Real content 1", "Real content 2"], method_used="playwright")

    with patch.object(fallback.httpx_scraper, "scrape", new_callable=AsyncMock, return_value=spa_page):
        with patch.object(fallback.playwright_scraper, "scrape", new_callable=AsyncMock, return_value=playwright_result) as mock_pw:
            result = await fallback.scrape("https://react-app.com")
            mock_pw.assert_called_once()
            assert result.method_used == "playwright"


@pytest.mark.asyncio
async def test_fallback_skips_playwright_on_good_content():
    fallback = FallbackScraper(min_paragraphs=2, min_content_length=100)

    good_page = ScrapedPage(
        url="https://example.com",
        body_paragraphs=["Para one here.", "Para two here."],
        content_length=600,
        method_used="httpx"
    )

    with patch.object(fallback.httpx_scraper, "scrape", new_callable=AsyncMock, return_value=good_page):
        with patch.object(fallback.playwright_scraper, "scrape", new_callable=AsyncMock) as mock_pw:
            result = await fallback.scrape("https://example.com")
            mock_pw.assert_not_called()
            assert result.method_used == "httpx"


@pytest.mark.asyncio
async def test_playwright_failure_propagates_after_httpx_failure():
    """If both scrapers fail, the Playwright error is raised."""
    from app.services.scraper.playwright_scraper import PlaywrightScraper
    fallback = FallbackScraper()

    with patch.object(fallback.httpx_scraper, "scrape", new_callable=AsyncMock, side_effect=ScraperError("httpx network error")):
        with patch.object(fallback.playwright_scraper, "scrape", new_callable=AsyncMock, side_effect=ScraperError("playwright launch failed")):
            with pytest.raises(ScraperError, match="playwright launch failed"):
                await fallback.scrape("https://broken-site.com")
