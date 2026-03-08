from __future__ import annotations


def reconcile_positions(local: list[dict], remote: list[dict]) -> list[dict]:
    remote_by_symbol = {p["symbol"]: p for p in remote}
    merged = []
    for l in local:
        merged.append(remote_by_symbol.get(l["symbol"], l))
    return merged
