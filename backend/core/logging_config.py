
import logging
from pathlib import Path


def setup_logging(log_level: str = "INFO") -> None:
    """
    Configure centralized application logging.

    Logs are written to both the terminal and a log file.
    """

    # Create the logs directory if it doesn't exist
    log_directory = Path("logs")
    log_directory.mkdir(exist_ok=True)

    log_file = log_directory / "nexusai.log"

    # Convert the string level into a logging constant
    numeric_level = getattr(
        logging,
        log_level.upper(),
        logging.INFO
    )

    # Define a common log format
    log_format = (
        "%(asctime)s | %(levelname)s | "
        "%(name)s | %(message)s"
    )

    # Configure logging
    logging.basicConfig(
        level=numeric_level,
        format=log_format,
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_file, encoding="utf-8"),
        ],
        force=True,
    )
