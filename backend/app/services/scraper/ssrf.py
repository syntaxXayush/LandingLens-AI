import socket
import ipaddress
import urllib.parse
from app.core.exceptions import LandingLensError

class SSRFError(LandingLensError):
    """Raised when a URL resolves to a forbidden internal/private IP address."""
    pass

def is_ip_allowed(ip_str: str) -> bool:
    """Check if an IP address is a public, non-reserved IP."""
    try:
        ip = ipaddress.ip_address(ip_str)
    except ValueError:
        return False

    if ip.is_loopback:
        return False
    if ip.is_private:
        return False
    if ip.is_link_local:
        return False
    if ip.is_multicast:
        return False
    if ip.is_reserved:
        return False
    if ip.is_unspecified:
        return False
        
    # Extra check for cloud metadata (169.254.169.254 is link-local, caught above, but be explicit)
    if str(ip) == "169.254.169.254":
        return False
        
    # Check for specific ranges not covered by is_private in older python versions
    if isinstance(ip, ipaddress.IPv4Address):
        if ip.exploded.startswith("127."):
            return False
        if ip.exploded == "0.0.0.0":
            return False
            
    return True

async def validate_url_safe(url: str) -> str:
    """
    Validate that a URL is HTTP/HTTPS and resolves to a public IP.
    Returns the URL if safe, raises SSRFError if forbidden.
    Note: For asyncio, DNS resolution is blocking by default in socket,
    but we can use loop.getaddrinfo.
    """
    import asyncio
    
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https"):
        raise SSRFError("Only HTTP and HTTPS URLs are allowed.")
        
    hostname = parsed.hostname
    if not hostname:
        raise SSRFError("Invalid URL hostname.")
        
    # If hostname is already a literal IP address, validate it directly
    try:
        ipaddress.ip_address(hostname)
        # It's a valid IP literal — check it
        if not is_ip_allowed(hostname):
            raise SSRFError(f"IP address {hostname} is forbidden.")
        return url
    except ValueError:
        pass  # It's a hostname, proceed to DNS resolution

    loop = asyncio.get_running_loop()
    try:
        # resolve hostname
        addr_info = await loop.getaddrinfo(hostname, None, proto=socket.IPPROTO_TCP)
    except socket.gaierror:
        raise SSRFError(f"Could not resolve hostname: {hostname}")
        
    for info in addr_info:
        ip = info[4][0]
        if not is_ip_allowed(ip):
            raise SSRFError(f"Hostname {hostname} resolves to forbidden IP: {ip}")
            
    return url
