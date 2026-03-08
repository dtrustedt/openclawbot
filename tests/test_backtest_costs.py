from mexc_bot.research.costs import apply_costs


def test_costs_reduce_return():
    raw = 0.01
    net = apply_costs(raw, cost_bps=10, funding_rate=0.001)
    assert net < raw
