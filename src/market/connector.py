"""
Binance Futures коннектор: REST + WebSocket (каркас).
"""
import time
import hmac
import hashlib
from typing import Dict, Optional
from urllib.parse import urlencode
import requests

from src.config.settings import settings
from src.utils.logger import get_logger


class BinanceFuturesClient:
    """Минимальный REST-клиент для Binance Futures.

    Реализует подписанные и публичные запросы; WS будет добавлен далее.
    """

    def __init__(self, api_key: Optional[str] = None, api_secret: Optional[str] = None):
        self.api_key = api_key or settings.binance_api_key
        self.api_secret = api_secret or settings.binance_api_secret
        self.base_url = (
            settings.futures_testnet_url if settings.use_testnet else settings.futures_base_url
        )
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})
        self.log = get_logger(self.__class__.__name__)

    def _sign(self, params: Dict) -> Dict:
        params = dict(params)
        params["timestamp"] = int(time.time() * 1000)
        query = urlencode(params, doseq=True)
        signature = hmac.new(self.api_secret.encode(), query.encode(), hashlib.sha256).hexdigest()
        params["signature"] = signature
        return params

    def _request(self, method: str, path: str, params: Optional[Dict] = None, signed: bool = False):
        params = params or {}
        if signed:
            params = self._sign(params)
        url = f"{self.base_url}{path}"
        resp = self.session.request(method, url, params=params, timeout=15)
        resp.raise_for_status()
        return resp.json()

    # Публичные
    def ping(self):
        return self._request("GET", "/fapi/v1/ping")

    def exchange_info(self):
        return self._request("GET", "/fapi/v1/exchangeInfo")

    def klines(self, symbol: str, interval: str = "1m", limit: int = 500, start_time: int | None = None, end_time: int | None = None):
        params: Dict = {"symbol": symbol, "interval": interval, "limit": limit}
        if start_time:
            params["startTime"] = start_time
        if end_time:
            params["endTime"] = end_time
        return self._request("GET", "/fapi/v1/klines", params)

    def funding_rate(self, symbol: str, limit: int = 100):
        params = {"symbol": symbol, "limit": limit}
        return self._request("GET", "/fapi/v1/fundingRate", params)

    def open_interest(self, symbol: str):
        params = {"symbol": symbol}
        return self._request("GET", "/futures/data/openInterestHist", params)
    
    def open_interest_stats(self, symbol: str):
        """Альтернативный метод для open interest"""
        params = {"symbol": symbol}
        return self._request("GET", "/fapi/v1/openInterest", params)

    # Приватные (пример)
    def account(self):
        return self._request("GET", "/fapi/v2/account", signed=True)

    def position_info(self, symbol: str | None = None):
        params: Dict = {}
        if symbol:
            params["symbol"] = symbol
        return self._request("GET", "/fapi/v2/positionRisk", params, signed=True)

    def order(self, symbol: str, side: str, type_: str, quantity: float | None = None, price: float | None = None, reduce_only: bool | None = None):
        params: Dict = {"symbol": symbol, "side": side, "type": type_}
        if quantity is not None:
            params["quantity"] = quantity
        if price is not None:
            params["price"] = price
        if reduce_only is not None:
            params["reduceOnly"] = str(reduce_only).lower()
        return self._request("POST", "/fapi/v1/order", params, signed=True)


