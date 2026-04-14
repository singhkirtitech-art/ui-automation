import pytest

from utils.assertions import (
    assert_json_keys,
    assert_non_empty_list,
    assert_response_time,
    assert_status,
)
from utils.helpers import parse_json

CAPSULE_FIELDS = [
    "id", "serial", "status", "reuse_count",
    "water_landings", "land_landings", "launches",
]

VALID_STATUSES = {"active", "retired", "unknown", "destroyed"}


# ── Positive ──────────────────────────────────────────────────────────────────

@pytest.mark.spacex
@pytest.mark.smoke
@pytest.mark.positive
def test_get_all_capsules_status(spacex_client):
    assert_status(spacex_client.get_all_capsules(), 200)


@pytest.mark.spacex
@pytest.mark.positive
def test_get_all_capsules_returns_non_empty_list(spacex_client):
    data = parse_json(spacex_client.get_all_capsules())
    assert_non_empty_list(data)


@pytest.mark.spacex
@pytest.mark.positive
def test_get_all_capsules_response_time(spacex_client):
    assert_response_time(spacex_client.get_all_capsules())


@pytest.mark.spacex
@pytest.mark.positive
def test_get_capsule_by_id_status(spacex_client, valid_capsule_id):
    assert_status(spacex_client.get_capsule_by_id(valid_capsule_id), 200)


@pytest.mark.spacex
@pytest.mark.positive
def test_get_capsule_by_id_matches(spacex_client, valid_capsule_id):
    data = parse_json(spacex_client.get_capsule_by_id(valid_capsule_id))
    assert data["id"] == valid_capsule_id


@pytest.mark.spacex
@pytest.mark.positive
def test_capsule_has_required_fields(spacex_client, valid_capsule_id):
    data = parse_json(spacex_client.get_capsule_by_id(valid_capsule_id))
    assert_json_keys(data, CAPSULE_FIELDS)


@pytest.mark.spacex
@pytest.mark.positive
def test_capsule_reuse_count_is_non_negative(spacex_client, valid_capsule_id):
    data = parse_json(spacex_client.get_capsule_by_id(valid_capsule_id))
    assert data["reuse_count"] >= 0


@pytest.mark.spacex
@pytest.mark.positive
def test_all_capsules_have_valid_status(spacex_client):
    capsules = parse_json(spacex_client.get_all_capsules())
    for capsule in capsules:
        assert capsule["status"] in VALID_STATUSES, (
            f"Capsule {capsule.get('id')} has unexpected status: {capsule['status']}"
        )


@pytest.mark.spacex
@pytest.mark.positive
def test_capsule_launches_is_list(spacex_client, valid_capsule_id):
    data = parse_json(spacex_client.get_capsule_by_id(valid_capsule_id))
    assert isinstance(data["launches"], list)


# ── Negative ──────────────────────────────────────────────────────────────────

@pytest.mark.spacex
@pytest.mark.negative
def test_get_capsule_invalid_id_returns_404(spacex_client):
    assert_status(spacex_client.get_capsule_by_id("invalid-capsule-xyz"), 404)
