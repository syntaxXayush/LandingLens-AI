"""Custom exception hierarchy for LandingLens AI."""


class LandingLensError(Exception):
    """Base exception for all LandingLens domain errors."""

    def __init__(self, message: str = "An unexpected error occurred"):
        self.message = message
        super().__init__(self.message)


class AnalysisNotFoundError(LandingLensError):
    """Raised when an analysis cannot be found by its public ID."""

    def __init__(self, public_id: str):
        self.public_id = public_id
        super().__init__(f"Analysis '{public_id}' not found")


class InvalidUrlError(LandingLensError):
    """Raised when a provided URL is malformed or unsafe."""

    def __init__(self, url: str, reason: str = "Invalid URL"):
        self.url = url
        super().__init__(f"{reason}: {url}")


class DuplicateAnalysisError(LandingLensError):
    """Raised when a duplicate analysis is detected."""

    def __init__(self, landing_url: str):
        self.landing_url = landing_url
        super().__init__(f"An analysis for '{landing_url}' is already in progress")


class ScraperError(LandingLensError):
    """Raised when the scraper fails to extract page content."""

    def __init__(self, url: str, reason: str = "Scraping failed"):
        self.url = url
        super().__init__(f"{reason} for URL: {url}")


class LLMProviderError(LandingLensError):
    """Raised when the LLM provider fails to generate a response."""

    def __init__(self, provider: str, reason: str = "LLM call failed"):
        self.provider = provider
        super().__init__(f"{reason} (provider: {provider})")


class SettingsNotFoundError(LandingLensError):
    """Raised when workspace settings cannot be found."""

    def __init__(self):
        super().__init__("Workspace settings not found")


class ValidationError(LandingLensError):
    """Raised when input validation fails at the service layer."""

    def __init__(self, field: str, reason: str):
        self.field = field
        super().__init__(f"Validation failed for '{field}': {reason}")
