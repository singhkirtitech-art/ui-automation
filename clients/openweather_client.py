"""
OpenWeatherMap API client — extends BaseClient and injects the
API key as a default query parameter on every request.
"""

from typing import Optional

import requests

from clients.base_client import BaseClient
from config.config import settings
from config.endpoints import OpenWeatherEndpoints


class OpenWeatherClient(BaseClient):
    """Client for the OpenWeatherMap API."""

    def __init__(self, api_key: Optional[str] = None):
        key = api_key or settings.OPENWEATHER_API_KEY
        # The API key is sent as the `appid` query parameter on every request
        super().__init__(
            base_url=settings.OPENWEATHER_BASE_URL,
            default_params={"appid": key},
        )

    # ── Current Weather ─────────────────────────────────────────

    def get_current_weather_by_city(
        self, city: str, units: str = "metric"
    ) -> requests.Response:
        """GET /data/2.5/weather?q={city}&units={units}"""
        return self.get(
            OpenWeatherEndpoints.CURRENT_WEATHER,
            params={"q": city, "units": units},
        )

    def get_current_weather_by_coords(
        self, lat: float, lon: float, units: str = "metric"
    ) -> requests.Response:
        """GET /data/2.5/weather?lat=...&lon=...&units=..."""
        return self.get(
            OpenWeatherEndpoints.CURRENT_WEATHER,
            params={"lat": lat, "lon": lon, "units": units},
        )

    # ── Geocoding ───────────────────────────────────────────────

    def get_geocoding_direct(
        self, city: str, limit: int = 5
    ) -> requests.Response:
        """GET /geo/1.0/direct?q={city}&limit={limit}"""
        return self.get(
            OpenWeatherEndpoints.GEOCODING_DIRECT,
            params={"q": city, "limit": limit},
        )

    def get_geocoding_reverse(
        self, lat: float, lon: float, limit: int = 5
    ) -> requests.Response:
        """GET /geo/1.0/reverse?lat=...&lon=...&limit=..."""
        return self.get(
            OpenWeatherEndpoints.GEOCODING_REVERSE,
            params={"lat": lat, "lon": lon, "limit": limit},
        )
