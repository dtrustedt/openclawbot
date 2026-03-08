from mexc_bot.execution.state import BotState


def test_single_position_default_limit():
    st = BotState(open_symbol=None)
    assert st.can_open(1)
    st.open_symbol = "ETH_USDT"
    assert not st.can_open(1)
