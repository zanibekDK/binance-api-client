"""
Strategy Engine: плагинная система стратегий с оценкой сигналов.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, List

from src.utils.logger import get_logger


@dataclass
class Signal:
    symbol: str
    side: str  # BUY/SELL/FLAT
    strength: float  # 0..1
    reason: str


class BaseStrategy(ABC):
    name: str = "base"

    @abstractmethod
    def generate(self, market_state: Dict) -> List[Signal]:
        ...


class StrategyEngine:
    def __init__(self, strategies: List[BaseStrategy] | None = None):
        self.strategies = strategies or []
        self.log = get_logger(self.__class__.__name__)

    def register(self, strategy: BaseStrategy):
        self.strategies.append(strategy)

    def run(self, market_state: Dict) -> List[Signal]:
        signals: List[Signal] = []
        for s in self.strategies:
            signals.extend(s.generate(market_state))
        self.log.info("Сгенерировано сигналов: %d", len(signals))
        return signals


