from __future__ import annotations

from mexc_bot.execution.orders import round_qty


def position_size(equity: float, risk_pct: float, stop_distance: float, price: float, vol_unit: float, min_vol: float, leverage_cap: float, imr: float) -> float:
    risk_usdt = equity * risk_pct
    raw_qty = risk_usdt / max(stop_distance, 1e-9)
    max_notional = equity * leverage_cap
    max_qty = max_notional / price
    qty = min(raw_qty, max_qty)
    qty = round_qty(qty, vol_unit)
    margin_needed = qty * price * imr
    if qty < min_vol or margin_needed > equity:
        return 0.0
    return qty
