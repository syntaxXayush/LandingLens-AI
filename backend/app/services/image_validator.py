import structlog
from dataclasses import dataclass
from typing import Optional
from fastapi import UploadFile
from app.core.exceptions import ValidationError

logger = structlog.get_logger(__name__)

@dataclass
class AdImageInput:
    """Represents a validated image ready for LLM consumption."""
    content: bytes
    mime_type: str
    filename: Optional[str]

class ImageValidationError(ValidationError):
    def __init__(self, message: str):
        super().__init__("screenshot", message)

def validate_magic_bytes(content: bytes) -> str:
    """
    Validates magic bytes to determine real image type, ignoring extension.
    Returns the MIME type string if valid, raises ImageValidationError otherwise.
    """
    if len(content) < 12:
        raise ImageValidationError("Image file is too small or empty.")
        
    # JPEG: FF D8 FF
    if content.startswith(b'\xff\xd8\xff'):
        return "image/jpeg"
        
    # PNG: 89 50 4E 47 0D 0A 1A 0A
    if content.startswith(b'\x89PNG\r\n\x1a\n'):
        return "image/png"
        
    # WEBP: RIFF....WEBP
    if content.startswith(b'RIFF') and content[8:12] == b'WEBP':
        return "image/webp"
        
    raise ImageValidationError("Unsupported image format. Only JPEG, PNG, and WEBP are allowed.")

async def process_screenshot_upload(file: Optional[UploadFile], max_size_mb: int = 10) -> Optional[AdImageInput]:
    """
    Validates an uploaded screenshot.
    Checks size limits, MIME type, and magic bytes.
    """
    if not file:
        return None
        
    if not file.filename:
        # A file upload field was sent but was empty
        return None

    # We read the file content into memory. Since max size is e.g. 10MB, this is acceptable for now.
    # To protect against OOM, we can read chunks and check size.
    max_bytes = max_size_mb * 1024 * 1024
    content = bytearray()
    
    while True:
        chunk = await file.read(1024 * 1024) # read 1MB at a time
        if not chunk:
            break
        content.extend(chunk)
        if len(content) > max_bytes:
            raise ImageValidationError(f"Image exceeds maximum allowed size of {max_size_mb}MB.")
            
    if len(content) == 0:
        raise ImageValidationError("Uploaded image is empty.")
        
    # Validate magic bytes and get real mime type
    mime_type = validate_magic_bytes(bytes(content))
    
    return AdImageInput(
        content=bytes(content),
        mime_type=mime_type,
        filename=file.filename
    )
