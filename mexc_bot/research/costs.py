from __future__ import annotations


def trade_cost_bps(maker_fee: float, taker_fee: float, slippage_bps: float, use_maker: bool = True) -> float:
    fee = maker_fee if use_maker else taker_fee
    return fee * 10000 + slippage_bps


def apply_costs(raw_return: float, cost_bps: float, funding_rate: float, hold_fraction_of_day: float = 0.125) -> float:
    return raw_return - cost_bps / 10000 - funding_rate * hold_fraction_of_day
