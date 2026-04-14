"""
Endpoint path constants for all APIs.
Keeps URLs in one place for easy maintenance.
"""


class SpaceXEndpoints:
    """SpaceX API v4 endpoints."""

    ROCKETS = "/rockets"
    ROCKET_BY_ID = "/rockets/{rocket_id}"
    LAUNCHES = "/launches"
    LAUNCH_BY_ID = "/launches/{launch_id}"
    CAPSULES = "/capsules"
    CAPSULE_BY_ID = "/capsules/{capsule_id}"
    COMPANY_INFO = "/company"


class OpenWeatherEndpoints:
    """OpenWeatherMap API endpoints."""

    CURRENT_WEATHER = "/data/2.5/weather"
    GEOCODING_DIRECT = "/geo/1.0/direct"
    GEOCODING_REVERSE = "/geo/1.0/reverse"
