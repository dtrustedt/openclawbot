from __future__ import annotations
from dataclasses import dataclass


@dataclass
class BotState:
    mode: str = "paper"
    live_enabled: bool = False
    open_symbol: str | None = None
    consecutive_losses: int = 0

    def can_open(self, max_positions: int = 1) -> bool:
        if max_positions <= 1:
            return self.open_symbol is None
        return True
