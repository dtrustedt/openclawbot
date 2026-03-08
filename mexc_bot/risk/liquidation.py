from __future__ import annotations


def liquidation_buffer_ok(entry: float, stop: float, mmr: float, buffer: float = 1.2) -> bool:
    dist = abs(entry - stop) / entry
    return dist > mmr * buffer
