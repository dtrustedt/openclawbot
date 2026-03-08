from __future__ import annotations
import numpy as np


def expectancy(returns: np.ndarray) -> float:
    return float(np.mean(returns)) if len(returns) else 0.0


def profit_factor(returns: np.ndarray) -> float:
    wins = returns[returns > 0].sum()
    losses = -returns[returns < 0].sum()
    return float(wins / losses) if losses > 0 else 0.0


def max_drawdown(equity: np.ndarray) -> float:
    if len(equity) == 0:
        return 0.0
    peak = np.maximum.accumulate(equity)
    dd = (equity - peak) / peak
    return float(dd.min())
