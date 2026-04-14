import pytest

from clients.openweather_client import OpenWeatherClient
from clients.spacex_client import SpaceXClient


@pytest.fixture(scope="session")
def spacex_client() -> SpaceXClient:
    return SpaceXClient()


@pytest.fixture(scope="session")
def openweather_client() -> OpenWeatherClient:
    return OpenWeatherClient()
