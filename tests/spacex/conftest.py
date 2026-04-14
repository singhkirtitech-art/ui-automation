import pytest

# Stable Falcon 9 ID — used for single-resource field checks
FALCON_9_ID = "5e9d0d95eda69973a809d1ec"


@pytest.fixture(scope="session")
def valid_rocket_id() -> str:
    return FALCON_9_ID


@pytest.fixture(scope="session")
def valid_launch_id(spacex_client) -> str:
    """Resolves the first available launch ID from the live API."""
    response = spacex_client.get_all_launches()
    launches = response.json()
    assert launches, "SpaceX /launches returned an empty list"
    return launches[0]["id"]


@pytest.fixture(scope="session")
def valid_capsule_id(spacex_client) -> str:
    """Resolves the first available capsule ID from the live API."""
    response = spacex_client.get_all_capsules()
    capsules = response.json()
    assert capsules, "SpaceX /capsules returned an empty list"
    return capsules[0]["id"]
