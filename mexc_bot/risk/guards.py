from __future__ import annotations
from datetime import datetime, timedelta


class RiskGuards:
    def __init__(self, daily_max_loss: float, max_consecutive_losses: int, cooldown_minutes: int):
        self.daily_max_loss = daily_max_loss
        self.max_consecutive_losses = max_consecutive_losses
        self.cooldown_minutes = cooldown_minutes
        self.day_start_equity = None
        self.consecutive_losses = 0
        self.cooldown_until = None

    def update_loss(self, pnl: float):
        if pnl < 0:
            self.consecutive_losses += 1
        else:
            self.consecutive_losses = 0
        if self.consecutive_losses >= self.max_consecutive_losses:
            self.cooldown_until = datetime.utcnow() + timedelta(minutes=self.cooldown_minutes)

    def allow_trade(self, equity: float) -> tuple[bool, str]:
        if self.day_start_equity is None:
            self.day_start_equity = equity
        if self.cooldown_until and datetime.utcnow() < self.cooldown_until:
            return False, "cooldown"
        dd = (equity - self.day_start_equity) / self.day_start_equity
        if dd <= -self.daily_max_loss:
            return False, "daily_max_loss"
        return True, "ok"
