
"""
Central configuration for HUMAN-AI CONTROL.

Developed by AAMUSH TECHNOLOGIES.
Developer: Dr. James K. Mushi, PhD.
"""

import os
from dataclasses import dataclass


def get_bool(value: str, default: bool = False) -> bool:
    """Convert environment variables into boolean values."""
    if value is None:
        return default

    return value.strip().lower() in {
        "true", "1", "yes", "on"
    }


@dataclass(frozen=True)
class Settings:
    """Application configuration settings."""

    app_name: str = "HUMAN-AI CONTROL"
    version: str = "0.1.0"
    organisation: str = "AAMUSH TECHNOLOGIES"

    environment: str = "development"
    debug: bool = False

    api_prefix: str = "/api/v1"

    @classmethod
    def from_environment(cls):
        """Load configuration from environment variables."""

        return cls(
            app_name=os.getenv(
                "APP_NAME",
                "HUMAN-AI CONTROL"
            ),
            version=os.getenv(
                "APP_VERSION",
                "0.1.0"
            ),
            organisation=os.getenv(
                "APP_ORGANISATION",
                "AAMUSH TECHNOLOGIES"
            ),
            environment=os.getenv(
                "APP_ENV",
                "development"
            ),
            debug=get_bool(
                os.getenv("APP_DEBUG"),
                default=False
            ),
            api_prefix=os.getenv(
                "API_PREFIX",
                "/api/v1"
            )
        )


settings = Settings.from_environment()
