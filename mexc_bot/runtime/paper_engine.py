from __future__ import annotations
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PaperEngine:
    def __init__(self, storage):
        self.storage = storage

    def run_once(self, symbol: str, decision: str):
        self.storage.append("decisions", {"ts": datetime.utcnow().isoformat(), "symbol": symbol, "strategy": "selected", "decision": decision, "reason": "paper"})
        logger.info("paper decision %s %s", symbol, decision)
