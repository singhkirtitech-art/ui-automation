from typing import Any, List

import requests

#Test will pass if actual status code == expected , else it fails and give beow message
# expected = 200
# response.status_code = 404
# Output - AssertionError: Expected HTTP 200, got 404. Body: Not Found...
#response.text[:500] - This prints first 500 characters from response text

def assert_status(response: requests.Response, expected: int) -> None:
    assert response.status_code == expected, (
        f"Expected HTTP {expected}, got {response.status_code}. "
        f"Body: {response.text[:500]}"
    )


def assert_json_keys(body: dict, keys: List[str]) -> None:
    missing = [k for k in keys if k not in body]
    assert not missing, f"Missing keys in response body: {missing}"


def assert_non_empty_list(body: Any) -> None:
    assert isinstance(body, list), f"Expected list, got {type(body).__name__}"
    assert len(body) > 0, "Expected non-empty list, got []"


def assert_response_time(response: requests.Response, max_ms: int = 5000) -> None:
    elapsed = int(response.elapsed.total_seconds() * 1000)
    assert elapsed <= max_ms, (
        f"Response time {elapsed} ms exceeded threshold {max_ms} ms"
    )
