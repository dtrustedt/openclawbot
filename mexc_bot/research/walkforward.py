from __future__ import annotations

from mexc_bot.research.backtest import run_backtest


def walk_forward(df, strategies, funding_rate: float, cost_bps: float, folds: int = 4) -> list[dict]:
    n = len(df)
    fold = max(n // (folds + 1), 1)
    results = []
    for strat in strategies:
        oos = []
        for i in range(1, folds + 1):
            train_end = i * fold
            test_end = min((i + 1) * fold, n)
            test = df.iloc[train_end:test_end]
            if len(test) < 80:
                continue
            res = run_backtest(test, strat, funding_rate, cost_bps)
            oos.append(res)
        if not oos:
            continue
        results.append(
            {
                "strategy": strat.name,
                "oos_expectancy": sum(x["expectancy"] for x in oos) / len(oos),
                "oos_profit_factor": sum(x["profit_factor"] for x in oos) / len(oos),
                "oos_net_pnl": sum(x["net_pnl"] for x in oos) / len(oos),
                "complexity": 1 if strat.name == "trend_pullback" else 2,
            }
        )
    return results
