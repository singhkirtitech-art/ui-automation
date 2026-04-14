import pytest

from utils.assertions import (
    assert_json_keys,
    assert_non_empty_list,
    assert_response_time,
    assert_status,
)
from utils.helpers import parse_json, pluck

LAUNCH_FIELDS = [
    "id", "name", "date_utc", "date_unix", "upcoming",
    "rocket", "launchpad", "flight_number",
]


# ── Positive ──────────────────────────────────────────────────────────────────

@pytest.mark.spacex
@pytest.mark.smoke
@pytest.mark.positive
def test_get_all_launches_status(spacex_client):
    assert_status(spacex_client.get_all_launches(), 200)


@pytest.mark.spacex
@pytest.mark.positive
def test_get_all_launches_returns_non_empty_list(spacex_client):
    data = parse_json(spacex_client.get_all_launches())
    assert_non_empty_list(data)


@pytest.mark.spacex
@pytest.mark.positive
def test_get_all_launches_response_time(spacex_client):
    assert_response_time(spacex_client.get_all_launches())


@pytest.mark.spacex
@pytest.mark.positive
def test_get_launch_by_id_status(spacex_client, valid_launch_id):
    assert_status(spacex_client.get_launch_by_id(valid_launch_id), 200)


@pytest.mark.spacex
@pytest.mark.positive
def test_get_launch_by_id_matches(spacex_client, valid_launch_id):
    data = parse_json(spacex_client.get_launch_by_id(valid_launch_id))
    assert data["id"] == valid_launch_id


@pytest.mark.spacex
@pytest.mark.positive
def test_launch_has_required_fields(spacex_client, valid_launch_id):
    data = parse_json(spacex_client.get_launch_by_id(valid_launch_id))
    assert_json_keys(data, LAUNCH_FIELDS)


@pytest.mark.spacex
@pytest.mark.positive
def test_launch_upcoming_is_bool(spacex_client, valid_launch_id):
    data = parse_json(spacex_client.get_launch_by_id(valid_launch_id))
    assert isinstance(data["upcoming"], bool)


@pytest.mark.spacex
@pytest.mark.positive
def test_all_launches_have_flight_numbers(spacex_client):
    launches = parse_json(spacex_client.get_all_launches())
    flight_numbers = pluck(launches, "flight_number")
    assert len(flight_numbers) == len(launches), "Some launches are missing flight_number"


@pytest.mark.spacex
@pytest.mark.positive
@pytest.mark.parametrize("field", ["name", "date_utc", "rocket"])
def test_launch_field_is_not_none(spacex_client, valid_launch_id, field):
    data = parse_json(spacex_client.get_launch_by_id(valid_launch_id))
    assert data.get(field) is not None, f"Field '{field}' is None"


# ── Negative ──────────────────────────────────────────────────────────────────

@pytest.mark.spacex
@pytest.mark.negative
def test_get_launch_invalid_id_returns_404(spacex_client):
    assert_status(spacex_client.get_launch_by_id("invalid-launch-xyz"), 404)
