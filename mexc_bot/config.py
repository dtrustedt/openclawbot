from __future__ import annotations

from pathlib import Path
from pydantic import BaseModel, Field
import yaml


class Settings(BaseModel):
    mode: str = "paper"
    live_trading: bool = False
    confirm_live_required: bool = True
    base_url: str = "https://api.mexc.com"
    ws_public_url: str = "wss://contract.mexc.com/edge"
    recv_window_header: str = "Recv-Window"
    recv_window_ms: int = 5000
    max_effective_leverage: float = 3
    allow_cross_margin: bool = False
    max_open_positions: int = 1
    risk_per_trade: float = Field(default=0.003, ge=0.0, le=0.02)
    daily_max_loss: float = 0.02
    max_consecutive_losses: int = 3
    loss_cooldown_minutes: int = 60
    drawdown_kill_switch: float = 0.12
    spread_bps_limit: float = 8
    depth_min_notional: float = 3000
    volatility_floor: float = 0.001
    volatility_ceiling: float = 0.03
    funding_abs_limit: float = 0.0006
    edge_safety_multiple: float = 1.25
    slippage_bps: float = 3
    default_timeframes: list[str] = ["1m", "5m", "15m"]
    data_dir: str = "data"
    db_path: str = "data/mexc_bot.sqlite"
    reports_dir: str = "reports"
    candidate_symbols: list[str] = ["ETH_USDT", "XRP_USDT", "XUI_USDT", "SUI_USDT"]


def load_settings(path: str = "config.example.yaml") -> Settings:
    cfg_path = Path(path)
    if not cfg_path.exists():
        return Settings()
    return Settings(**yaml.safe_load(cfg_path.read_text()))
