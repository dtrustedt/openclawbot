from __future__ import annotations
import pandas as pd
from mexc_bot.strategy.base import Strategy


class TrendPullbackStrategy(Strategy):
    name = "trend_pullback"

    def signal(self, df: pd.DataFrame) -> int:
        if len(df) < 50:
            return 0
        close = df["close"].astype(float)
        ema_fast = close.ewm(span=20).mean()
        ema_slow = close.ewm(span=50).mean()
        if ema_fast.iloc[-1] > ema_slow.iloc[-1] and close.iloc[-1] < ema_fast.iloc[-1]:
            return 1
        if ema_fast.iloc[-1] < ema_slow.iloc[-1] and close.iloc[-1] > ema_fast.iloc[-1]:
            return -1
        return 0
