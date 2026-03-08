from mexc_bot.execution.orders import map_open_side, map_close_side


def test_order_side_mapping():
    assert map_open_side("long") == 1
    assert map_open_side("short") == 3
    assert map_close_side("long") == 4
    assert map_close_side("short") == 2
