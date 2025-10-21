"""
Backtester: каркас для прогона стратегий на истории с базовыми метриками.
"""
from dataclasses import dataclass
from typing import List


@dataclass
class BacktestResult:
    cagr: float
    sharpe: float
    max_drawdown: float


class Backtester:
    def run(self, signals: List, prices: List[float]) -> BacktestResult:
        # Каркас: реализовать позже
        return BacktestResult(cagr=0.0, sharpe=0.0, max_drawdown=0.0)


