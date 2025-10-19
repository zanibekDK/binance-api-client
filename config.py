"""
Конфигурационный файл для Binance API
"""
import os
from typing import Optional

class BinanceConfig:
    """Класс для управления конфигурацией Binance API"""
    
    def __init__(self):
        # API ключи (можно задать через переменные окружения или напрямую)
        self.api_key: str = os.getenv('BINANCE_API_KEY', 'jXbInhVfQD6n9UAsZekO026YnR06Dr0PztdrjsEDKUnqqZY45E1hgh7Vs8VxhBl2')
        self.api_secret: str = os.getenv('BINANCE_API_SECRET', 'CTFM0MSFVtR0pzu3hBuV0Fplh8LU74U9ULVNkwzpU1msO4XHW8b2GWTmICWtKwFR')
        
        # Базовые URL для API
        self.base_url = 'https://api.binance.com'
        self.testnet_url = 'https://testnet.binance.vision'
        
        # Настройки для тестирования
        self.use_testnet = False
        
    def get_base_url(self) -> str:
        """Возвращает базовый URL в зависимости от режима"""
        return self.testnet_url if self.use_testnet else self.base_url
    
    def set_testnet(self, use_testnet: bool = True):
        """Переключить на тестовую сеть"""
        self.use_testnet = use_testnet
    
    def validate_keys(self) -> bool:
        """Проверяет, что API ключи заданы"""
        return bool(self.api_key and self.api_secret)

# Глобальный экземпляр конфигурации
config = BinanceConfig()

