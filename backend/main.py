
import logging

from backend.core.config import settings
from backend.core.logging_config import setup_logging


def main() -> None:
    """Start the NexusAI application."""

    setup_logging(settings.log_level)

    logger = logging.getLogger("nexusai")

    logger.info("Starting NexusAI application")

    logger.info("Application: %s", settings.app_name)
    logger.info("Environment: %s", settings.environment)
    logger.info("Debug Mode: %s", settings.debug)

    logger.info("NexusAI application started successfully")


if __name__ == "__main__":
    main()
