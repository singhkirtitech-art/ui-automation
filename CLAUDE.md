# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then set OPENWEATHER_API_KEY
```

## Running Tests

```bash
pytest                                                                    # all tests
pytest -m smoke                                                           # by marker
pytest -m "spacex and positive"                                           # combine markers
pytest tests/spacex/test_rockets.py                                       # single file
pytest tests/spacex/test_rockets.py::test_get_all_rockets_status          # single test
pytest --reruns 2                                                         # retry flaky tests
pytest --alluredir=reports/allure-results                                 # Allure output
```

## Architecture

**Layer flow:** `config/` → `clients/base_client.py` → concrete clients → `tests/`

- **`config/config.py`** — `Settings` singleton reads `.env` at import time. All clients consume `settings` directly; no config is passed at call sites.
- **`config/endpoints.py`** — URL path constants with `{param}` placeholders for path interpolation via `_build_url`.
- **`clients/base_client.py`** — `BaseClient` owns the `requests.Session`, retry strategy (exponential back-off via `urllib3.Retry`), timeout, `default_params`/headers merging, and request/response logging. All HTTP methods return raw `requests.Response`.
- **`clients/openweather_client.py`** — Passes `{"appid": key}` as `default_params` to `BaseClient.__init__`, so the API key is appended to every request automatically.
- **`utils/assertions.py`** — Shared helpers (`assert_status`, `assert_json_keys`, `assert_non_empty_list`, `assert_response_time`). Use these in all test files.
- **`tests/conftest.py`** — Session-scoped `spacex_client` and `openweather_client` fixtures shared across all tests.
- **`tests/spacex/conftest.py`** — `valid_rocket_id` (Falcon 9, hard-coded), `valid_launch_id` / `valid_capsule_id` resolved dynamically from the live API.
- **`tests/openweather/conftest.py`** — `valid_city` ("London"), `valid_coords` (London lat/lon).

**Adding a new API client:** subclass `BaseClient`, pass base URL and any auth as `default_params`, add endpoint constants to `config/endpoints.py`, add fixtures in a new `tests/<api>/conftest.py`.

## Markers

`smoke`, `regression`, `spacex`, `openweather`, `positive`, `negative` — defined in `pytest.ini`.
