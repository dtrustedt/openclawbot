from __future__ import annotations

import math


def round_price(price: float, price_unit: float) -> float:
    return math.floor(price / price_unit) * price_unit


def round_qty(qty: float, vol_unit: float) -> float:
    return math.floor(qty / vol_unit) * vol_unit


def map_open_side(direction: str) -> int:
    return 1 if direction == "long" else 3


def map_close_side(direction: str) -> int:
    return 4 if direction == "long" else 2
