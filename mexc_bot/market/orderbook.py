from __future__ import annotations

def spread_bps(best_bid: float, best_ask: float) -> float:
    mid = (best_bid + best_ask) / 2
    return (best_ask - best_bid) / mid * 10000
