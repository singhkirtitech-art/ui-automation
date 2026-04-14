# API Automation Framework — SpaceX & OpenWeather

Pytest-based API test framework covering the [SpaceX API v4](https://github.com/r-spacex/SpaceX-API) and [OpenWeatherMap API](https://openweathermap.org/api).

---

## Tech Stack

| Tool | Purpose |
|---|---|
| `pytest` | Test runner |
| `requests` | HTTP client |
| `python-dotenv` | Environment config |
| `pytest-html` | HTML reporting |
| `pytest-rerunfailures` | Flaky test retry |
| `allure-pytest` | Allure reporting (optional) |

---

## Project Structure

```
├── clients/
│   ├── base_client.py          # Shared HTTP client (retry, logging, session)
│   ├── spacex_client.py        # SpaceX API methods
│   └── openweather_client.py   # OpenWeather API methods (injects API key)
├── config/
│   ├── config.py               # Settings singleton (reads .env)
│   └── endpoints.py            # URL path constants
├── tests/
│   ├── conftest.py             # Session-scoped client fixtures
│   ├── spacex/
│   │   ├── conftest.py         # SpaceX test data fixtures
│   │   ├── test_rockets.py
│   │   ├── test_launches.py
│   │   └── test_capsules.py
│   └── openweather/
│       ├── conftest.py         # OWM test data fixtures
│       ├── test_current_weather.py
│       └── test_geocoding.py
├── utils/
│   ├── assertions.py           # assert_status, assert_json_keys, assert_response_time, …
│   └── helpers.py              # parse_json, pluck
├── .env.example
├── pytest.ini
├── requirements.txt
└── Jenkinsfile
```

---

## Setup

```bash
# 1. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment variables
cp .env.example .env
# Edit .env and set OPENWEATHER_API_KEY
```

---

## Running Tests

```bash
# All tests
pytest

# By marker
pytest -m smoke
pytest -m spacex
pytest -m openweather
pytest -m "spacex and positive"
pytest -m "negative"

# Single file
pytest tests/spacex/test_rockets.py

# Single test
pytest tests/spacex/test_rockets.py::test_get_all_rockets_status

# Re-run failures up to 2 times
pytest --reruns 2

# Exclude a marker
pytest -m "not negative"
```

---

## Markers

| Marker | Description |
|---|---|
| `smoke` | Fast sanity checks — run on every commit |
| `regression` | Full suite |
| `spacex` | SpaceX API tests only |
| `openweather` | OpenWeather API tests only |
| `positive` | Expected-success scenarios |
| `negative` | Error / failure scenarios |

---

## Reporting

### HTML (default — generated automatically after every run)

```
reports/report.html
```

### Allure (optional)

```bash
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

---

## Environment Variables

See `.env.example` for the full list. Only `OPENWEATHER_API_KEY` is required; everything else has a sensible default.

---

## CI/CD — Jenkins

The `Jenkinsfile` defines a parameterised pipeline:

1. **Setup** — creates a venv and installs `requirements.txt`
2. **Run Tests** — runs pytest filtered by the `MARKER` build parameter (default: all)
3. **Post** — publishes the HTML report via the *HTML Publisher* plugin

Required Jenkins credential: `openweather-api-key` (Secret text).
