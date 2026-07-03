import uuid

def generate_public_id(prefix: str) -> str:
    """Generate a short public ID with a prefix, e.g., an_8f3a92"""
    # Use part of a UUID4 for shortness, similar to Stripe
    short_uuid = str(uuid.uuid4()).split('-')[0]
    return f"{prefix}_{short_uuid}"
