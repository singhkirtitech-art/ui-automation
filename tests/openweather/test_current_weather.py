import pytest

from clients.openweather_client import OpenWeatherClient
from utils.assertions import (
    assert_json_keys,
    assert_response_time,
    assert_status,
)
from utils.helpers import parse_json

WEATHER_FIELDS = ["coord", "weather", "main", "wind", "sys", "name", "cod"]
MAIN_FIELDS = ["temp", "feels_like", "temp_min", "temp_max", "pressure", "humidity"]


# ── Positive ──────────────────────────────────────────────────────────────────

@pytest.mark.openweather
@pytest.mark.smoke
@pytest.mark.positive
def test_current_weather_by_city_status(openweather_client, valid_city):
    assert_status(openweather_client.get_current_weather_by_city(valid_city), 200)


@pytest.mark.openweather
@pytest.mark.positive
def test_current_weather_response_fields(openweather_client, valid_city):
    data = parse_json(openweather_client.get_current_weather_by_city(valid_city))
    assert_json_keys(data, WEATHER_FIELDS)
    assert_json_keys(data["main"], MAIN_FIELDS)


@pytest.mark.openweather
@pytest.mark.positive
def test_current_weather_response_time(openweather_client, valid_city):
    assert_response_time(openweather_client.get_current_weather_by_city(valid_city))


@pytest.mark.openweather
@pytest.mark.positive
@pytest.mark.parametrize("city,units", [
    ("London", "metric"),
    ("Tokyo", "metric"),
    ("New York", "imperial"),
    ("Sydney", "metric"),
    ("Berlin", "standard"),
])
def test_current_weather_multiple_cities(openweather_client, city, units):
    response = openweather_client.get_current_weather_by_city(city, units=units)
    assert_status(response, 200)
    data = parse_json(response)
    assert data.get("cod") == 200


@pytest.mark.openweather
@pytest.mark.positive
def test_current_weather_by_coords_status(openweather_client, valid_coords):
    response = openweather_client.get_current_weather_by_coords(**valid_coords)
    assert_status(response, 200)


@pytest.mark.openweather
@pytest.mark.positive
def test_current_weather_by_coords_has_fields(openweather_client, valid_coords):
    data = parse_json(openweather_client.get_current_weather_by_coords(**valid_coords))
    assert_json_keys(data, WEATHER_FIELDS)


@pytest.mark.openweather
@pytest.mark.positive
def test_weather_temp_is_numeric(openweather_client, valid_city):
    data = parse_json(openweather_client.get_current_weather_by_city(valid_city))
    assert isinstance(data["main"]["temp"], (int, float))


@pytest.mark.openweather
@pytest.mark.positive
def test_weather_humidity_in_valid_range(openweather_client, valid_city):
    data = parse_json(openweather_client.get_current_weather_by_city(valid_city))
    humidity = data["main"]["humidity"]
    assert 0 <= humidity <= 100, f"Humidity {humidity} is out of range [0, 100]"


# ── Negative ──────────────────────────────────────────────────────────────────

@pytest.mark.openweather
@pytest.mark.negative
def test_current_weather_invalid_city_returns_404(openweather_client):
    assert_status(
        openweather_client.get_current_weather_by_city("NotARealCityXYZ99999"), 404
    )


@pytest.mark.openweather
@pytest.mark.negative
def test_current_weather_invalid_api_key_returns_401():
    client = OpenWeatherClient(api_key="invalid_key_abc123")
    assert_status(client.get_current_weather_by_city("London"), 401)


@pytest.mark.openweather
@pytest.mark.negative
@pytest.mark.parametrize("city", ["@#$%!", "   ", "12345"])
def test_current_weather_malformed_city(openweather_client, city):
    response = openweather_client.get_current_weather_by_city(city)
    assert response.status_code in (400, 404), (
        f"Expected 400 or 404 for city={city!r}, got {response.status_code}"
    )
