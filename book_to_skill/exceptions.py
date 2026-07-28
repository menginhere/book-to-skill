class ExtractionError(Exception):
    """Raised when a single file cannot be extracted (non-fatal in batch mode)."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
