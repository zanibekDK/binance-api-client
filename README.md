# Binance API Client

Полнофункциональный клиент для работы с Binance API на Python.

## 🚀 Возможности

- ✅ Получение рыночных данных (цены, статистика, исторические данные)
- ✅ Управление аккаунтом (балансы, информация)
- ✅ Торговые операции (создание, отмена ордеров)
- ✅ Безопасная работа с API ключами
- ✅ Поддержка тестовой сети
- ✅ Обработка ошибок и исключений
- ✅ Подробные примеры использования

## 📦 Установка

1. Клонируйте репозиторий или скачайте файлы
2. Установите зависимости:

```bash
pip install -r requirements.txt
```

## 🔑 Настройка API ключей

### Способ 1: Прямая настройка в коде
API ключи уже настроены в файле `config.py`:

```python
# В config.py уже указаны ваши ключи
api_key = 'jXbInhVfQD6n9UAsZekO026YnR06Dr0PztdrjsEDKUnqqZY45E1hgh7Vs8VxhBl2'
api_secret = 'CTFM0MSFVtR0pzu3hBuV0Fplh8LU74U9ULVNkwzpU1msO4XHW8b2GWTmICWtKwFR'
```

### Способ 2: Переменные окружения (рекомендуется)
Создайте файл `.env` в корне проекта:

```env
BINANCE_API_KEY=ваш_api_ключ
BINANCE_API_SECRET=ваш_api_секрет
```

## 🎯 Быстрый старт

### Базовое использование

```python
from binance_client import BinanceClient

# Создаем клиент
client = BinanceClient()

# Получаем цену BTC
btc_price = client.get_ticker_price('BTCUSDT')
print(f"Цена BTC: ${btc_price['price']}")

# Получаем статистику за 24 часа
stats = client.get_24hr_ticker('BTCUSDT')
print(f"Изменение за 24ч: {stats['priceChangePercent']}%")
```

### Получение рыночных данных

```python
# Получение всех торговых пар
all_prices = client.get_ticker_price()

# Получение исторических данных
klines = client.get_klines('BTCUSDT', '1h', limit=24)
for kline in klines:
    print(f"Время: {kline[0]}, Цена: {kline[4]}")
```

### Работа с аккаунтом

```python
# Получение информации об аккаунте
account = client.get_account_info()
print(f"Тип аккаунта: {account['accountType']}")

# Получение балансов
balances = client.get_balance()
for balance in balances:
    if float(balance['free']) > 0:
        print(f"{balance['asset']}: {balance['free']}")
```

### Торговые операции

```python
# Создание лимитного ордера на покупку
order = client.create_order(
    symbol='BTCUSDT',
    side='BUY',
    order_type='LIMIT',
    quantity=0.001,
    price=30000,
    time_in_force='GTC'
)

# Получение открытых ордеров
open_orders = client.get_open_orders('BTCUSDT')

# Отмена ордера
if open_orders:
    cancel_result = client.cancel_order('BTCUSDT', open_orders[0]['orderId'])
```

## 📊 Примеры использования

Запустите файл с примерами:

```bash
python examples.py
```

Этот скрипт покажет:
- Проверку соединения с сервером
- Получение рыночных данных
- Информацию об аккаунте
- Историю ордеров
- И многое другое

## 🔧 Конфигурация

### Переключение на тестовую сеть

```python
from config import config

# Включить тестовую сеть
config.set_testnet(True)

# Создать клиент с тестовой сетью
client = BinanceClient()
```

### Проверка API ключей

```python
from config import config

if config.validate_keys():
    print("API ключи настроены корректно")
else:
    print("Ошибка: API ключи не настроены")
```

## 📚 API Методы

### Публичные методы
- `get_server_time()` - время сервера
- `get_exchange_info()` - информация о бирже
- `get_ticker_price(symbol)` - текущие цены
- `get_24hr_ticker(symbol)` - статистика за 24 часа
- `get_klines(symbol, interval, limit)` - исторические данные

### Приватные методы (требуют API ключи)
- `get_account_info()` - информация об аккаунте
- `get_balance(asset)` - балансы
- `create_order(...)` - создание ордера
- `get_open_orders(symbol)` - открытые ордера
- `cancel_order(symbol, order_id)` - отмена ордера
- `get_order_history(symbol)` - история ордеров

## ⚠️ Важные замечания

1. **Безопасность**: Никогда не публикуйте ваши API ключи в открытом доступе
2. **Тестирование**: Сначала тестируйте на тестовой сети
3. **Лимиты**: Соблюдайте лимиты API запросов
4. **Торговля**: Будьте осторожны с реальными торговыми операциями

## 🛠️ Структура проекта

```
BINANCE/
├── binance_client.py    # Основной клиент API
├── config.py           # Конфигурация и ключи
├── examples.py         # Примеры использования
├── requirements.txt    # Зависимости
└── README.md          # Документация
```

## 🐛 Обработка ошибок

```python
from binance_client import BinanceAPIError

try:
    result = client.get_ticker_price('INVALID_SYMBOL')
except BinanceAPIError as e:
    print(f"Ошибка API: {e}")
```

## 📞 Поддержка

При возникновении проблем:
1. Проверьте правильность API ключей
2. Убедитесь в наличии интернет-соединения
3. Проверьте лимиты API запросов
4. Изучите документацию Binance API

## 🔗 Полезные ссылки

- [Официальная документация Binance API](https://binance-docs.github.io/apidocs/spot/en/)
- [Тестовая сеть Binance](https://testnet.binance.vision/)
- [API ключи в Binance](https://www.binance.com/en/my/settings/api-management)

---

**Удачной торговли! 🚀**

