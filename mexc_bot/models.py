from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class Mode(str, Enum):
    BACKTEST = "backtest"
    PAPER = "paper"
    LIVE = "live"


@dataclass
class ContractSpec:
    symbol: str
    price_unit: float
    vol_unit: float
    contract_size: float
    min_vol: float
    maker_fee_rate: float
    taker_fee_rate: float
    initial_margin_rate: float
    maintenance_margin_rate: float
    position_open_type: int
    state: int
    api_allowed: bool


@dataclass
class OrderRequest:
    symbol: str
    side: int
    order_type: int
    vol: float
    price: Optional[float] = None
    open_type: int = 1
    reduce_only: bool = False
    external_oid: Optional[str] = None


@dataclass
class TradeSignal:
    symbol: str
    side: int
    confidence: float
    stop_distance: float
    take_profit_distance: float


@dataclass
class RiskDecision:
    allowed: bool
    reason: str
