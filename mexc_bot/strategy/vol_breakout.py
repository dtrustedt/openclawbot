from __future__ import annotations
import pandas as pd
from mexc_bot.strategy.base import Strategy


class VolCompressionBreakoutStrategy(Strategy):
    name = "vol_breakout"

    def signal(self, df: pd.DataFrame) -> int:
        if len(df) < 40:
            return 0
        close = df["close"].astype(float)
        ret = close.pct_change().fillna(0)
        recent = ret.iloc[-20:].std()
        long_std = ret.iloc[-100:].std() if len(ret) >= 100 else ret.std()
        if recent < long_std * 0.7:
            high = close.iloc[-20:].max()
            low = close.iloc[-20:].min()
            if close.iloc[-1] > high * 0.999:
                return 1
            if close.iloc[-1] < low * 1.001:
                return -1
        return 0
