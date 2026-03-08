from __future__ import annotations

import pandas as pd
from mexc_bot.api.rest import MEXCRestClient


def fetch_kline(client: MEXCRestClient, symbol: str, interval: str = "Min1", limit: int = 1000) -> pd.DataFrame:
    data = client.request("GET", f"/api/v1/contract/kline/{symbol}", params={"interval": interval, "limit": limit}).get("data", {})
    df = pd.DataFrame(data)
    if df.empty:
        return df
    df = df.rename(columns={"time": "ts"})
    return df
