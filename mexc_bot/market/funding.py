from __future__ import annotations
from mexc_bot.api.rest import MEXCRestClient


def funding_rate(client: MEXCRestClient, symbol: str) -> float:
    res = client.request("GET", f"/api/v1/contract/funding_rate/{symbol}")
    return float(res.get("data", {}).get("fundingRate", 0.0))
