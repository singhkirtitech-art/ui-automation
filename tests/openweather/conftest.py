import pytest


@pytest.fixture(scope="session")
def valid_city() -> str:
    return "London"


@pytest.fixture(scope="session")
def valid_coords() -> dict:
    # London, UK
    return {"lat": 51.5074, "lon": -0.1278}
