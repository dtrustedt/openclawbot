from __future__ import annotations
import pandas as pd
from mexc_bot.strategy.base import Strategy


class RegimeAwareMeanReversionStrategy(Strategy):
    name = "mean_reversion"

    def signal(self, df: pd.DataFrame) -> int:
        if len(df) < 40:
            return 0
        close = df["close"].astype(float)
        ma = close.rolling(20).mean()
        std = close.rolling(20).std()
        z = (close - ma) / std
        trend = close.pct_change(20).iloc[-1]
        if abs(trend) < 0.02:
            if z.iloc[-1] < -1.8:
                return 1
            if z.iloc[-1] > 1.8:
                return -1
        return 0
