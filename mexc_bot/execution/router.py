from __future__ import annotations
import logging

from mexc_bot.models import OrderRequest

logger = logging.getLogger(__name__)


class ExecutionRouter:
    def __init__(self, rest_client, state):
        self.rest = rest_client
        self.state = state

    def submit(self, order: OrderRequest) -> dict:
        if not self.state.live_enabled:
            return {"mode": "paper", "accepted": True, "order": order.__dict__}
        try:
            return self.rest.request("POST", "/api/v1/private/order/submit", json_body=order.__dict__, private=True)
        except Exception as exc:
            logger.error("Live order failed, degrading to paper mode: %s", exc)
            self.state.live_enabled = False
            self.state.mode = "paper"
            return {"mode": "paper-fallback", "accepted": True, "reason": str(exc)}
