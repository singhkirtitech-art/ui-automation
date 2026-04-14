"""
Configuration module — loads environment variables from .env file
and provides centralized settings for the framework.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from project root
_env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=_env_path)


class Settings:
    """Centralised configuration read from environment variables."""

    # ── SpaceX API ──────────────────────────────────────────────
    SPACEX_BASE_URL: str = os.getenv("SPACEX_BASE_URL", "https://api.spacexdata.com/v4")

    # ── OpenWeather API ─────────────────────────────────────────
    OPENWEATHER_BASE_URL: str = os.getenv("OPENWEATHER_BASE_URL", "https://api.openweathermap.org")
    OPENWEATHER_API_KEY: str = os.getenv("OPENWEATHER_API_KEY", "")

    # ── HTTP / Retry settings ───────────────────────────────────
    REQUEST_TIMEOUT: int = int(os.getenv("REQUEST_TIMEOUT", "30"))
    RETRY_TOTAL: int = int(os.getenv("RETRY_TOTAL", "3"))
    RETRY_BACKOFF_FACTOR: float = float(os.getenv("RETRY_BACKOFF_FACTOR", "0.5"))
    RETRY_STATUS_FORCELIST: list = [500, 502, 503, 504]

    # ── Logging ─────────────────────────────────────────────────
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")


settings = Settings()
