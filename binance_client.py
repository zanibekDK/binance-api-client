"""
Основной клиент для работы с Binance API
"""
import requests
import time
import hmac
import hashlib
from urllib.parse import urlencode
from typing import Dict, List, Optional, Union
from config import config

class BinanceAPIError(Exception):
    """Исключение для ошибок Binance API"""
    pass

class BinanceClient:
    """Клиент для работы с Binance API"""
    
    def __init__(self, api_key: str = None, api_secret: str = None):
        """
        Инициализация клиента
        
        Args:
            api_key: API ключ (если не указан, берется из конфига)
            api_secret: API секрет (если не указан, берется из конфига)
        """
        self.api_key = api_key or config.api_key
        self.api_secret = api_secret or config.api_secret
        self.base_url = config.get_base_url()
        self.session = requests.Session()
        
        # Устанавливаем заголовки
        self.session.headers.update({
            'X-MBX-APIKEY': self.api_key,
            'Content-Type': 'application/json'
        })
    
    def _generate_signature(self, query_string: str) -> str:
        """Генерирует подпись для запроса"""
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
    
    def _make_request(self, method: str, endpoint: str, params: Dict = None, signed: bool = False) -> Dict:
        """
        Выполняет HTTP запрос к API
        
        Args:
            method: HTTP метод (GET, POST, etc.)
            endpoint: API endpoint
            params: Параметры запроса
            signed: Нужна ли подпись для запроса
            
        Returns:
            Ответ от API
        """
        if params is None:
            params = {}
        
        # Добавляем timestamp для подписанных запросов
        if signed:
            params['timestamp'] = int(time.time() * 1000)
        
        # Создаем query string
        query_string = urlencode(params)
        
        # Добавляем подпись если нужно
        if signed:
            signature = self._generate_signature(query_string)
            query_string += f'&signature={signature}'
        
        # Формируем URL
        url = f"{self.base_url}{endpoint}"
        if query_string:
            url += f"?{query_string}"
        
        try:
            response = self.session.request(method, url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise BinanceAPIError(f"Ошибка запроса: {e}")
        except ValueError as e:
            raise BinanceAPIError(f"Ошибка парсинга JSON: {e}")
    
    # === ПУБЛИЧНЫЕ API ===
    
    def get_server_time(self) -> Dict:
        """Получить время сервера"""
        return self._make_request('GET', '/api/v3/time')
    
    def get_exchange_info(self) -> Dict:
        """Получить информацию о бирже"""
        return self._make_request('GET', '/api/v3/exchangeInfo')
    
    def get_ticker_price(self, symbol: str = None) -> Union[Dict, List[Dict]]:
        """
        Получить цену тикера
        
        Args:
            symbol: Символ пары (например, 'BTCUSDT'). Если не указан, вернет все пары
        """
        params = {}
        if symbol:
            params['symbol'] = symbol
        return self._make_request('GET', '/api/v3/ticker/price', params)
    
    def get_24hr_ticker(self, symbol: str = None) -> Union[Dict, List[Dict]]:
        """
        Получить статистику за 24 часа
        
        Args:
            symbol: Символ пары. Если не указан, вернет все пары
        """
        params = {}
        if symbol:
            params['symbol'] = symbol
        return self._make_request('GET', '/api/v3/ticker/24hr', params)
    
    def get_klines(self, symbol: str, interval: str, limit: int = 500, start_time: int = None, end_time: int = None) -> List:
        """
        Получить исторические данные свечей
        
        Args:
            symbol: Символ пары (например, 'BTCUSDT')
            interval: Интервал (1m, 5m, 1h, 1d, etc.)
            limit: Количество свечей (максимум 1000)
            start_time: Время начала (timestamp в миллисекундах)
            end_time: Время окончания (timestamp в миллисекундах)
        """
        params = {
            'symbol': symbol,
            'interval': interval,
            'limit': limit
        }
        if start_time:
            params['startTime'] = start_time
        if end_time:
            params['endTime'] = end_time
        
        return self._make_request('GET', '/api/v3/klines', params)
    
    # === ПРИВАТНЫЕ API ===
    
    def get_account_info(self) -> Dict:
        """Получить информацию об аккаунте"""
        return self._make_request('GET', '/api/v3/account', signed=True)
    
    def get_balance(self, asset: str = None) -> Union[Dict, List[Dict]]:
        """
        Получить баланс аккаунта
        
        Args:
            asset: Конкретный актив. Если не указан, вернет все балансы
        """
        account_info = self.get_account_info()
        balances = account_info.get('balances', [])
        
        if asset:
            for balance in balances:
                if balance['asset'] == asset:
                    return balance
            return {'asset': asset, 'free': '0.00000000', 'locked': '0.00000000'}
        
        return balances
    
    def create_order(self, symbol: str, side: str, order_type: str, quantity: float = None, 
                    price: float = None, time_in_force: str = 'GTC') -> Dict:
        """
        Создать ордер
        
        Args:
            symbol: Символ пары (например, 'BTCUSDT')
            side: Направление ('BUY' или 'SELL')
            order_type: Тип ордера ('MARKET', 'LIMIT', etc.)
            quantity: Количество
            price: Цена (для лимитных ордеров)
            time_in_force: Время действия ордера
        """
        params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'timeInForce': time_in_force
        }
        
        if quantity:
            params['quantity'] = str(quantity)
        if price:
            params['price'] = str(price)
        
        return self._make_request('POST', '/api/v3/order', params, signed=True)
    
    def get_open_orders(self, symbol: str = None) -> List[Dict]:
        """
        Получить открытые ордера
        
        Args:
            symbol: Символ пары. Если не указан, вернет все открытые ордера
        """
        params = {}
        if symbol:
            params['symbol'] = symbol
        
        return self._make_request('GET', '/api/v3/openOrders', params, signed=True)
    
    def cancel_order(self, symbol: str, order_id: int) -> Dict:
        """
        Отменить ордер
        
        Args:
            symbol: Символ пары
            order_id: ID ордера
        """
        params = {
            'symbol': symbol,
            'orderId': order_id
        }
        
        return self._make_request('DELETE', '/api/v3/order', params, signed=True)
    
    def get_order_history(self, symbol: str = None, limit: int = 500) -> List[Dict]:
        """
        Получить историю ордеров
        
        Args:
            symbol: Символ пары
            limit: Количество ордеров
        """
        params = {'limit': limit}
        if symbol:
            params['symbol'] = symbol
        
        return self._make_request('GET', '/api/v3/allOrders', params, signed=True)
    
    # === УТИЛИТЫ ===
    
    def get_symbol_info(self, symbol: str) -> Optional[Dict]:
        """
        Получить информацию о торговой паре
        
        Args:
            symbol: Символ пары
        """
        exchange_info = self.get_exchange_info()
        for symbol_info in exchange_info.get('symbols', []):
            if symbol_info['symbol'] == symbol:
                return symbol_info
        return None
    
    def format_quantity(self, symbol: str, quantity: float) -> str:
        """
        Форматирует количество согласно правилам символа
        
        Args:
            symbol: Символ пары
            quantity: Количество для форматирования
        """
        symbol_info = self.get_symbol_info(symbol)
        if not symbol_info:
            return str(quantity)
        
        # Получаем правила для количества
        for filter_info in symbol_info.get('filters', []):
            if filter_info['filterType'] == 'LOT_SIZE':
                step_size = float(filter_info['stepSize'])
                precision = len(str(step_size).split('.')[-1].rstrip('0'))
                return f"{quantity:.{precision}f}"
        
        return str(quantity)

