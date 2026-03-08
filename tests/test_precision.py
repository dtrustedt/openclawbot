from mexc_bot.execution.orders import round_price, round_qty


def test_rounding_helpers():
    assert round_price(123.456, 0.1) == 123.4
    assert round_qty(1.234, 0.01) == 1.23
