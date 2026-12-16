
class NexusAIException(Exception):
    """Base exception for all NexusAI application errors."""


class ConfigurationError(NexusAIException):
    """Raised when application configuration is invalid."""


class DataValidationError(NexusAIException):
    """Raised when input data fails validation."""


class ModelError(NexusAIException):
    """Raised when an ML model operation fails."""


class DatabaseError(NexusAIException):
    """Raised when a database operation fails."""
