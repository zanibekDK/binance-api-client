"""
Data Collector: сбор рыночных данных и метрик для Binance Futures.
"""
from typing import Dict, Any, List
from datetime import datetime
from sqlalchemy.orm import Session

from src.market.connector import BinanceFuturesClient
from src.utils.logger import get_logger
from src.db.models import OHLCV, FundingRate


class DataCollector:
    def __init__(self, client: BinanceFuturesClient | None = None):
        self.client = client or BinanceFuturesClient()
        self.log = get_logger(self.__class__.__name__)

    def collect_klines(self, symbol: str, interval: str = "1m", limit: int = 500) -> List[List[Any]]:
        self.log.info("Сбор свечей %s %s", symbol, interval)
        return self.client.klines(symbol=symbol, interval=interval, limit=limit)

    def collect_funding_rate(self, symbol: str) -> Dict[str, Any]:
        self.log.info("Сбор funding rate %s", symbol)
        rates = self.client.funding_rate(symbol=symbol, limit=1)
        return rates[0] if rates else {}

    # Сохранение в БД
    def save_klines(self, db: Session, symbol: str, klines: List[List[Any]]):
        rows = []
        for k in klines:
            rows.append(
                OHLCV(
                    symbol=symbol,
                    open_time=int(k[0]),
                    open=float(k[1]),
                    high=float(k[2]),
                    low=float(k[3]),
                    close=float(k[4]),
                    volume=float(k[5]),
                )
            )
        db.bulk_save_objects(rows)
        db.commit()

    def save_funding(self, db: Session, symbol: str, item: Dict[str, Any]):
        if not item:
            return
        row = FundingRate(
            symbol=symbol,
            time=int(item.get("fundingTime", 0)),
            rate=float(item.get("fundingRate", 0.0)),
        )
        db.add(row)
        db.commit()


