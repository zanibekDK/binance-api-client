"""
Простая EMA стратегия для демонстрации.
"""
import pandas as pd
import numpy as np
from typing import Dict, List

from src.strategy.engine import BaseStrategy, Signal


class EMAStrategy(BaseStrategy):
    name = "ema_cross"

    def __init__(self, fast_period: int = 12, slow_period: int = 26):
        self.fast_period = fast_period
        self.slow_period = slow_period

    def generate(self, market_state: Dict) -> List[Signal]:
        signals: List[Signal] = []
        if "klines" not in market_state:
            return signals

        klines = market_state["klines"]
        if len(klines) < self.slow_period:
            return signals

        # Конвертируем в DataFrame
        df = pd.DataFrame(klines, columns=[
            "open_time", "open", "high", "low", "close", "volume",
            "close_time", "quote_volume", "trades", "taker_buy_base",
            "taker_buy_quote", "ignore"
        ])
        df["close"] = df["close"].astype(float)

        # Вычисляем EMA
        df["ema_fast"] = df["close"].ewm(span=self.fast_period).mean()
        df["ema_slow"] = df["close"].ewm(span=self.slow_period).mean()

        # Сигналы пересечения
        current_fast = df["ema_fast"].iloc[-1]
        current_slow = df["ema_slow"].iloc[-1]
        prev_fast = df["ema_fast"].iloc[-2]
        prev_slow = df["ema_slow"].iloc[-2]

        if current_fast > current_slow and prev_fast <= prev_slow:
            signals.append(Signal(
                symbol=market_state.get("symbol", "BTCUSDT"),
                side="BUY",
                strength=0.7,
                reason=f"EMA {self.fast_period} пересекла EMA {self.slow_period} вверх"
            ))
        elif current_fast < current_slow and prev_fast >= prev_slow:
            signals.append(Signal(
                symbol=market_state.get("symbol", "BTCUSDT"),
                side="SELL",
                strength=0.7,
                reason=f"EMA {self.fast_period} пересекла EMA {self.slow_period} вниз"
            ))

        return signals
