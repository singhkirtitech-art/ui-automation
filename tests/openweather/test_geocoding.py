import pytest

from utils.assertions import (
    assert_json_keys,
    assert_non_empty_list,
    assert_response_time,
    assert_status,
)
from utils.helpers import parse_json

GEO_FIELDS = ["name", "lat", "lon", "country"]


# ── Positive ──────────────────────────────────────────────────────────────────

@pytest.mark.openweather
@pytest.mark.smoke
@pytest.mark.positive
def test_geocoding_direct_status(openweather_client):
    assert_status(openweather_client.get_geocoding_direct("London"), 200)


@pytest.mark.openweather
@pytest.mark.positive
def test_geocoding_direct_returns_list(openweather_client):
    data = parse_json(openweather_client.get_geocoding_direct("London"))
    assert_non_empty_list(data)


@pytest.mark.openweather
@pytest.mark.positive
def test_geocoding_direct_result_fields(openweather_client):
    data = parse_json(openweather_client.get_geocoding_direct("London"))
    assert_json_keys(data[0], GEO_FIELDS)


@pytest.mark.openweather
@pytest.mark.positive
def test_geocoding_direct_response_time(openweather_client):
    assert_response_time(openweather_client.get_geocoding_direct("London"))


@pytest.mark.openweather
@pytest.mark.positive
@pytest.mark.parametrize("city,expected_country", [
    ("London", "GB"),
    ("Tokyo", "JP"),
    ("Paris", "FR"),
    ("Berlin", "DE"),
])
def test_geocoding_direct_country_code(openweather_client, city, expected_country):
    response = openweather_client.get_geocoding_direct(city, limit=1)
    data = parse_json(response)
    assert_non_empty_list(data)
    assert data[0]["country"] == expected_country


@pytest.mark.openweather
@pytest.mark.positive
@pytest.mark.parametrize("limit", [1, 3, 5])
def test_geocoding_direct_limit_respected(openweather_client, limit):
    data = parse_json(openweather_client.get_geocoding_direct("London", limit=limit))
    assert len(data) <= limit


@pytest.mark.openweather
@pytest.mark.positive
def test_geocoding_direct_lat_lon_are_numeric(openweather_client):
    data = parse_json(openweather_client.get_geocoding_direct("London", limit=1))
    assert isinstance(data[0]["lat"], (int, float))
    assert isinstance(data[0]["lon"], (int, float))


@pytest.mark.openweather
@pytest.mark.positive
def test_geocoding_reverse_status(openweather_client, valid_coords):
    assert_status(openweather_client.get_geocoding_reverse(**valid_coords), 200)


@pytest.mark.openweather
@pytest.mark.positive
def test_geocoding_reverse_returns_list(openweather_client, valid_coords):
    data = parse_json(openweather_client.get_geocoding_reverse(**valid_coords))
    assert_non_empty_list(data)


@pytest.mark.openweather
@pytest.mark.positive
def test_geocoding_reverse_result_fields(openweather_client, valid_coords):
    data = parse_json(openweather_client.get_geocoding_reverse(**valid_coords))
    assert_json_keys(data[0], GEO_FIELDS)


@pytest.mark.openweather
@pytest.mark.positive
def test_geocoding_reverse_response_time(openweather_client, valid_coords):
    assert_response_time(openweather_client.get_geocoding_reverse(**valid_coords))


# ── Negative ──────────────────────────────────────────────────────────────────

@pytest.mark.openweather
@pytest.mark.negative
def test_geocoding_direct_nonexistent_city_returns_empty(openweather_client):
    data = parse_json(openweather_client.get_geocoding_direct("NotARealCityXYZ99999"))
    assert data == [], f"Expected empty list for fake city, got {data}"


@pytest.mark.openweather
@pytest.mark.negative
def test_geocoding_reverse_extreme_coords_returns_200(openweather_client):
    # Valid lat/lon range but remote location — API should still respond 200
    response = openweather_client.get_geocoding_reverse(lat=90.0, lon=0.0)
    assert response.status_code in (200,), (
        f"Unexpected status {response.status_code} for extreme coords"
    )
