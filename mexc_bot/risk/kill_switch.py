from __future__ import annotations


def kill_switch_triggered(peak_equity: float, current_equity: float, max_drawdown: float) -> bool:
    if peak_equity <= 0:
        return False
    dd = (peak_equity - current_equity) / peak_equity
    return dd >= max_drawdown
