from __future__ import annotations
import numpy as np
import pandas as pd

from mexc_bot.research.costs import apply_costs
from mexc_bot.metrics import expectancy, profit_factor, max_drawdown


def run_backtest(df: pd.DataFrame, strategy, funding_rate: float, cost_bps: float) -> dict:
    close = df["close"].astype(float)
    returns = close.pct_change().fillna(0).values
    strat_ret = []
    for i in range(60, len(df) - 1):
        sig = strategy.signal(df.iloc[: i + 1])
        raw = returns[i + 1] * sig
        strat_ret.append(apply_costs(raw, cost_bps, funding_rate))
    arr = np.array(strat_ret)
    eq = np.cumprod(1 + arr)
    return {
        "net_pnl": float(eq[-1] - 1) if len(eq) else 0.0,
        "expectancy": expectancy(arr),
        "profit_factor": profit_factor(arr),
        "max_drawdown": max_drawdown(eq),
        "win_rate": float((arr > 0).mean()) if len(arr) else 0.0,
        "turnover": float((arr != 0).sum() / max(len(arr), 1)),
        "returns": arr,
    }
