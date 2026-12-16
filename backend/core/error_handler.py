
import logging

from backend.core.exceptions import NexusAIException

logger = logging.getLogger("nexusai")


def handle_application_error(error: NexusAIException) -> str:
    """
    Log a NexusAI application error and return a safe message.
    """

    logger.error(
        "%s: %s",
        type(error).__name__,
        error,
    )

    return str(error)
