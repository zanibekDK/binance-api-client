"""
Execution Layer: создание и управление ордерами (каркас), задел под TWAP/VWAP.
"""
from typing import Dict

from src.market.connector import BinanceFuturesClient


class Executor:
    def __init__(self, client: BinanceFuturesClient | None = None):
        self.client = client or BinanceFuturesClient()

    def create_market_order(self, symbol: str, side: str, quantity: float) -> Dict:
        # Каркас: реализовать /fapi/v1/order
        return {"symbol": symbol, "side": side, "qty": quantity, "type": "MARKET"}


