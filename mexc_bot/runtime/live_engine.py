from __future__ import annotations
import logging

logger = logging.getLogger(__name__)


class LiveEngine:
    def __init__(self, router):
        self.router = router

    def submit(self, order):
        return self.router.submit(order)
