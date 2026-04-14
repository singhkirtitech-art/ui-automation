import pytest

from utils.assertions import (
    assert_json_keys,
    assert_non_empty_list,
    assert_response_time,
    assert_status,
)
from utils.helpers import parse_json

ROCKET_FIELDS = [
    "id", "name", "active", "stages", "boosters", "cost_per_launch",
    "success_rate_pct", "first_flight", "country", "company", "description",
]

KNOWN_ROCKETS = [
    ("5e9d0d95eda69955f709d1eb", "Falcon 1"),
    ("5e9d0d95eda69973a809d1ec", "Falcon 9"),
    ("5e9d0d95eda69974db09d1ed", "Falcon Heavy"),
    ("5e9d0d96eda699382d09d1ee", "Starship"),
]


# ── Positive ──────────────────────────────────────────────────────────────────

@pytest.mark.spacex
@pytest.mark.smoke
@pytest.mark.positive
def test_get_all_rockets_status(spacex_client):
    assert_status(spacex_client.get_all_rockets(), 200)


@pytest.mark.spacex
@pytest.mark.positive
def test_get_all_rockets_returns_non_empty_list(spacex_client):
    data = parse_json(spacex_client.get_all_rockets())
    assert_non_empty_list(data)


@pytest.mark.spacex
@pytest.mark.positive
def test_get_all_rockets_response_time(spacex_client):
    assert_response_time(spacex_client.get_all_rockets())


@pytest.mark.spacex
@pytest.mark.positive
@pytest.mark.parametrize("rocket_id,expected_name", KNOWN_ROCKETS)
def test_get_rocket_by_id_name_matches(spacex_client, rocket_id, expected_name):
    response = spacex_client.get_rocket_by_id(rocket_id)
    assert_status(response, 200)
    data = parse_json(response)
    assert data["id"] == rocket_id
    assert data["name"] == expected_name


@pytest.mark.spacex
@pytest.mark.positive
def test_rocket_has_required_fields(spacex_client, valid_rocket_id):
    data = parse_json(spacex_client.get_rocket_by_id(valid_rocket_id))
    assert_json_keys(data, ROCKET_FIELDS)


@pytest.mark.spacex
@pytest.mark.positive
def test_rocket_active_field_is_bool(spacex_client, valid_rocket_id):
    data = parse_json(spacex_client.get_rocket_by_id(valid_rocket_id))
    assert isinstance(data["active"], bool)


@pytest.mark.spacex
@pytest.mark.positive
def test_rocket_cost_per_launch_is_positive(spacex_client, valid_rocket_id):
    data = parse_json(spacex_client.get_rocket_by_id(valid_rocket_id))
    assert data["cost_per_launch"] > 0


# ── Negative ──────────────────────────────────────────────────────────────────

@pytest.mark.spacex
@pytest.mark.negative
def test_get_rocket_invalid_id_returns_404(spacex_client):
    assert_status(spacex_client.get_rocket_by_id("invalid-rocket-xyz"), 404)


@pytest.mark.spacex
@pytest.mark.negative
def test_get_rocket_random_string_returns_404(spacex_client):
    assert_status(spacex_client.get_rocket_by_id("000000000000000000000000"), 404)
