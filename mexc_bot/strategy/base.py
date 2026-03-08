from __future__ import annotations
from abc import ABC, abstractmethod
import pandas as pd


class Strategy(ABC):
    name = "base"

    @abstractmethod
    def signal(self, df: pd.DataFrame) -> int:
        """Return 1 long, -1 short, 0 flat."""
