from mexc_bot.api.symbol_resolver import resolve_symbols


def test_xui_fallback_to_sui():
    contracts = [
        {"symbol": "ETH_USDT", "state": 0, "apiAllowed": True, "priceUnit": 0.1, "volUnit": 0.01, "contractSize": 0.01, "minVol": 0.01},
        {"symbol": "XRP_USDT", "state": 0, "apiAllowed": True, "priceUnit": 0.0001, "volUnit": 1, "contractSize": 1, "minVol": 1},
        {"symbol": "XUI_USDT", "state": 1, "apiAllowed": False, "priceUnit": 0.001, "volUnit": 1, "contractSize": 1, "minVol": 1},
        {"symbol": "SUI_USDT", "state": 0, "apiAllowed": True, "priceUnit": 0.001, "volUnit": 1, "contractSize": 1, "minVol": 1},
    ]
    syms = [s.symbol for s in resolve_symbols(contracts)]
    assert "SUI_USDT" in syms
    assert "XUI_USDT" not in syms
