"""
Reusable base HTTP client with:
- configurable base URL
- automatic retry with exponential back-off
- timeout handling
- request / response logging
- support for path parameters, query parameters, headers, and JSON body
"""

import logging
from typing import Any, Dict, Optional

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from config.config import settings

logger = logging.getLogger(__name__)


class BaseClient:
    """Generic REST API client built on top of requests.Session."""

    def __init__(
        self,
        base_url: str,
        default_params: Optional[Dict[str, str]] = None,
        default_headers: Optional[Dict[str, str]] = None,
        timeout: int = settings.REQUEST_TIMEOUT,
    ):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.default_params = default_params or {}
        self.session = requests.Session()

        # Merge default headers
        if default_headers:
            self.session.headers.update(default_headers)

        # Configure retry strategy
        retry_strategy = Retry(
            total=settings.RETRY_TOTAL,
            backoff_factor=settings.RETRY_BACKOFF_FACTOR,
            status_forcelist=settings.RETRY_STATUS_FORCELIST,
            allowed_methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
            raise_on_status=False,
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

    # ── helpers ─────────────────────────────────────────────────

    def _build_url(self, path: str, path_params: Optional[Dict[str, str]] = None) -> str:
        """Build full URL, substituting path parameters like {rocket_id}."""
        if path_params:
            path = path.format(**path_params)
        return f"{self.base_url}{path}"

    def _merge_params(self, params: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Merge caller-supplied query params with default params (e.g. API key)."""
        merged = {**self.default_params}
        if params:
            merged.update(params)
        return merged

    def _log_request(self, method: str, url: str, **kwargs):
        logger.info("➜  %s %s", method.upper(), url)
        if kwargs.get("params"):
            logger.debug("   query params: %s", kwargs["params"])
        if kwargs.get("json"):
            logger.debug("   json body:    %s", kwargs["json"])

    def _log_response(self, response: requests.Response):
        logger.info("✓  %s  %s (%s ms)", response.status_code, response.reason,
                     int(response.elapsed.total_seconds() * 1000))
        logger.debug("   response body: %.500s", response.text)

    # ── public HTTP methods ─────────────────────────────────────

    def get(
        self,
        path: str,
        path_params: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> requests.Response:
        url = self._build_url(path, path_params)
        merged_params = self._merge_params(params)
        self._log_request("GET", url, params=merged_params)
        response = self.session.get(
            url, params=merged_params, headers=headers, timeout=self.timeout, **kwargs
        )
        self._log_response(response)
        return response

    def post(
        self,
        path: str,
        path_params: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> requests.Response:
        url = self._build_url(path, path_params)
        merged_params = self._merge_params(params)
        self._log_request("POST", url, params=merged_params, json=json)
        response = self.session.post(
            url, params=merged_params, json=json, headers=headers, timeout=self.timeout, **kwargs
        )
        self._log_response(response)
        return response

    def put(
        self,
        path: str,
        path_params: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> requests.Response:
        url = self._build_url(path, path_params)
        merged_params = self._merge_params(params)
        self._log_request("PUT", url, params=merged_params, json=json)
        response = self.session.put(
            url, params=merged_params, json=json, headers=headers, timeout=self.timeout, **kwargs
        )
        self._log_response(response)
        return response

    def delete(
        self,
        path: str,
        path_params: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> requests.Response:
        url = self._build_url(path, path_params)
        merged_params = self._merge_params(params)
        self._log_request("DELETE", url, params=merged_params)
        response = self.session.delete(
            url, params=merged_params, headers=headers, timeout=self.timeout, **kwargs
        )
        self._log_response(response)
        return response
