
import os
from dataclasses import dataclass

from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Stores application configuration."""

    app_name: str
    environment: str
    debug: bool
    log_level: str

    @classmethod
    def from_env(cls) -> "Settings":
        """Create settings using environment variables."""

        debug_value = os.getenv("DEBUG", "false").lower()

        return cls(
            app_name=os.getenv("APP_NAME", "NexusAI"),
            environment=os.getenv("APP_ENV", "development"),
            debug=debug_value in {"true", "1", "yes", "on"},
            log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
        )


settings = Settings.from_env()
