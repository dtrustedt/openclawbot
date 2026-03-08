from __future__ import annotations


def should_force_flatten(unrealized_pnl: float, threshold: float = -0.02) -> bool:
    return unrealized_pnl <= threshold
