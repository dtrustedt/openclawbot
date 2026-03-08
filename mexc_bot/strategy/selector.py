from __future__ import annotations


def pick_robust(results: list[dict]) -> dict | None:
    survivors = [r for r in results if r["oos_expectancy"] > 0 and r["oos_profit_factor"] > 1.05]
    if not survivors:
        return None
    survivors.sort(key=lambda x: (x["complexity"], -x["oos_expectancy"]))
    return survivors[0]
