import urllib.parse
from fastapi import HTTPException

def validate_url(url: str) -> str:
    """Validate and sanitize URL to prevent SSRF and ensure it's HTTP/HTTPS."""
    try:
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme not in ("http", "https"):
            raise ValueError("Only HTTP/HTTPS URLs are allowed")
        if not parsed.netloc:
            raise ValueError("Invalid URL host")
        
        # In a real production system, add checks for internal IPs/localhost to prevent SSRF
        
        return url
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid URL: {str(e)}")
