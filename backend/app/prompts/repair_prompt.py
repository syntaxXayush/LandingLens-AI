def build_repair_prompt(invalid_json: str, validation_error: str) -> str:
    """Prompt for repairing a schema-invalid JSON response."""
    
    return f"""
You previously returned a JSON response that failed strict schema validation.
Please fix the JSON and return ONLY valid JSON.

=== VALIDATION ERROR ===
{validation_error}

=== ORIGINAL INVALID JSON ===
{invalid_json}

=== INSTRUCTIONS ===
Fix the errors mentioned above. Do not change the overall structure, just fix the specific fields that failed validation (e.g., ensuring scores are integers between 0 and 100, priorities are exactly 'high', 'medium', or 'low', etc.).
Return ONLY raw JSON.
"""
