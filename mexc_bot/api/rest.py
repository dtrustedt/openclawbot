from __future__ import annotations

import logging
from typing import Any

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from mexc_bot.api.auth import build_parameter_string, sign, timestamp_ms

logger = logging.getLogger(__name__)


class MEXCRestClient:
    def __init__(self, base_url: str, api_key: str = "", api_secret: str = "", recv_window_header: str = "Recv-Window", recv_window_ms: int = 5000):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.api_secret = api_secret
        self.recv_window_header = recv_window_header
        self.recv_window_ms = recv_window_ms
        self.client = httpx.Client(timeout=15)

    @retry(wait=wait_exponential(multiplier=1, min=1, max=8), stop=stop_after_attempt(3))
    def request(self, method: str, path: str, params: dict | None = None, json_body: dict | None = None, private: bool = False) -> dict[str, Any]:
        headers = {}
        if private:
            ts = timestamp_ms()
            pstr = build_parameter_string(method, params=params, json_body=json_body)
            headers = {
                "ApiKey": self.api_key,
                "Request-Time": ts,
                self.recv_window_header: str(self.recv_window_ms),
                "Signature": sign(self.api_key, self.api_secret, ts, pstr),
            }
        resp = self.client.request(method=method.upper(), url=f"{self.base_url}{path}", params=params, json=json_body, headers=headers)
        if resp.status_code == 429:
            logger.warning("Rate limited by exchange")
            raise RuntimeError("rate limited")
        resp.raise_for_status()
        return resp.json()

    def ping(self) -> dict:
        return self.request("GET", "/api/v1/contract/ping")

    def server_time(self) -> int:
        data = self.request("GET", "/api/v1/contract/ping")
        return int(data.get("data", 0) or 0)
