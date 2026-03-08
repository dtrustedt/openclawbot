from mexc_bot.risk.guards import RiskGuards


def test_consecutive_loss_cooldown():
    g = RiskGuards(0.02, 3, 60)
    g.update_loss(-1)
    g.update_loss(-1)
    g.update_loss(-1)
    allowed, reason = g.allow_trade(20)
    assert not allowed
    assert reason == "cooldown"
