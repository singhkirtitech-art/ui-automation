"""
SpaceX API client — thin wrapper around BaseClient with
convenience methods for common SpaceX endpoints.
"""

from typing import Optional

import requests

from clients.base_client import BaseClient
from config.config import settings
from config.endpoints import SpaceXEndpoints


class SpaceXClient(BaseClient):
    """Client for the SpaceX public API (v4)."""

    def __init__(self):
        super().__init__(base_url=settings.SPACEX_BASE_URL)

    # ── Rockets ─────────────────────────────────────────────────

    def get_all_rockets(self) -> requests.Response:
        """GET /rockets — list every rocket."""
        return self.get(SpaceXEndpoints.ROCKETS)

    def get_rocket_by_id(self, rocket_id: str) -> requests.Response:
        """GET /rockets/{rocket_id}"""
        return self.get(
            SpaceXEndpoints.ROCKET_BY_ID,
            path_params={"rocket_id": rocket_id},
        )

    # ── Launches ────────────────────────────────────────────────

    def get_all_launches(self) -> requests.Response:
        """GET /launches — list every launch."""
        return self.get(SpaceXEndpoints.LAUNCHES)

    def get_launch_by_id(self, launch_id: str) -> requests.Response:
        """GET /launches/{launch_id}"""
        return self.get(
            SpaceXEndpoints.LAUNCH_BY_ID,
            path_params={"launch_id": launch_id},
        )

    # ── Capsules ────────────────────────────────────────────────

    def get_all_capsules(self) -> requests.Response:
        """GET /capsules — list every capsule."""
        return self.get(SpaceXEndpoints.CAPSULES)

    def get_capsule_by_id(self, capsule_id: str) -> requests.Response:
        """GET /capsules/{capsule_id}"""
        return self.get(
            SpaceXEndpoints.CAPSULE_BY_ID,
            path_params={"capsule_id": capsule_id},
        )

    # ── Company info ────────────────────────────────────────────

    def get_company_info(self) -> requests.Response:
        """GET /company"""
        return self.get(SpaceXEndpoints.COMPANY_INFO)
