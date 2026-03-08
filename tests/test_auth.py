from mexc_bot.api.auth import build_parameter_string, sign


def test_get_param_sorting_and_sign():
    p = build_parameter_string("GET", {"b": 2, "a": 1, "c": None})
    assert p == "a=1&b=2"
    sig = sign("key", "secret", "123", p)
    assert len(sig) == 64
