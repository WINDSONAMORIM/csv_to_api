class AppError(Exception):
    """Base class for application exceptions."""
    pass

class CSVReadError(AppError):
    """Exception raised for errors in the CSV reading process."""
    pass

class APIClientError(AppError):
    """Exception raised for errors during API client operations."""
    pass
