from typing import Any, List

import requests


def parse_json(response: requests.Response) -> Any:
    """Return parsed JSON body; raise AssertionError on invalid JSON."""
    try:
        return response.json()
    except Exception as exc:
        raise AssertionError(
            f"Response is not valid JSON: {exc}. Body: {response.text[:500]}"
        ) from exc


def pluck(items: List[dict], key: str) -> List[Any]:
    """Extract a single field from every dict in a list."""
    return [item[key] for item in items if key in item]
