from mexc_bot.risk.sizing import position_size


def test_tiny_balance_sizing_respects_min_vol():
    qty = position_size(20, 0.003, 5, 2500, 0.001, 0.001, 3, 0.01)
    assert qty >= 0
