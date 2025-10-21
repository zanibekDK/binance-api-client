# 🤖 AI Trading Bot для Binance Futures

Полнофункциональный AI-торговый бот для криптовалютных фьючерсов Binance с поддержкой машинного обучения, анализа новостей и автоматической торговли.

## 🚀 Возможности

- ✅ **Binance Futures API** - полная поддержка REST и WebSocket
- ✅ **Сбор данных** - OHLCV, funding rate, open interest в TimescaleDB
- ✅ **Стратегии** - EMA, RSI, Bollinger Bands, ML-модели
- ✅ **Risk Management** - ATR-размер позиций, стоп-лоссы, лимиты
- ✅ **NLP анализ** - анализ новостей и тональности
- ✅ **Dashboard** - Streamlit интерфейс с графиками
- ✅ **Telegram уведомления** - алерты и отчеты
- ✅ **Backtesting** - тестирование стратегий на истории
- ✅ **Self-Learning** - RL обучение и адаптация

## 📦 Установка

### Локальная разработка

1. **Клонируйте репозиторий:**
```bash
git clone https://github.com/zanibekDK/binance-api-client.git
cd binance-api-client
```

2. **Установите зависимости:**
```bash
pip install -r requirements.txt
```

3. **Настройте переменные окружения:**
```bash
cp .env.example .env
# Отредактируйте .env файл с вашими API ключами
```

4. **Запустите PostgreSQL/TimescaleDB:**
```bash
# Через Docker
docker run -d --name timescaledb \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_DB=trading \
  -p 5432:5432 \
  timescale/timescaledb:latest-pg14
```

5. **Инициализируйте БД:**
```bash
python src/db/init_db.py
```

6. **Запустите бота:**
```bash
python main.py
```

### Docker Compose (рекомендуется)

1. **Настройте .env файл:**
```bash
cp .env.example .env
# Добавьте ваши API ключи в .env
```

2. **Запустите все сервисы:**
```bash
docker-compose up -d
```

3. **Проверьте логи:**
```bash
docker-compose logs -f app
```

## 🎯 Быстрый старт

### 1. Тестирование соединения
```python
from src.market.connector import BinanceFuturesClient

client = BinanceFuturesClient()
print(client.ping())  # Проверка соединения
```

### 2. Сбор данных
```python
from src.data.collector import DataCollector
from src.db.database import SessionLocal

collector = DataCollector()
with SessionLocal() as db:
    # Собираем свечи BTCUSDT
    klines = collector.collect_klines("BTCUSDT", "1h", 100)
    collector.save_klines(db, "BTCUSDT", klines)
    print(f"Сохранено {len(klines)} свечей")
```

### 3. Запуск стратегии
```python
from src.strategy.engine import StrategyEngine
from src.strategy.ema_strategy import EMAStrategy

# Создаем движок стратегий
engine = StrategyEngine()
engine.register(EMAStrategy(fast_period=12, slow_period=26))

# Получаем сигналы
market_state = {"klines": klines, "symbol": "BTCUSDT"}
signals = engine.run(market_state)
print(f"Получено сигналов: {len(signals)}")
```

### 4. Dashboard
```bash
# Запустите Streamlit dashboard
streamlit run src/dashboard/app.py
```

## 📊 Архитектура

```
src/
├── market/          # Binance Futures API
├── data/            # Сбор и хранение данных
├── strategy/        # Торговые стратегии
├── risk/            # Управление рисками
├── execution/       # Исполнение ордеров
├── nlp/             # NLP анализ новостей
├── backtest/        # Тестирование стратегий
├── rl/              # Self-learning
├── dashboard/       # Streamlit UI
├── db/              # База данных
└── config/          # Конфигурация
```

## 🔧 Конфигурация

### Переменные окружения (.env)

```env
# Binance API
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_secret
BINANCE_USE_TESTNET=true

# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/trading

# OpenAI для NLP
OPENAI_API_KEY=your_openai_key

# Telegram уведомления
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
```

### Настройка стратегий

```python
# EMA стратегия
strategy = EMAStrategy(fast_period=12, slow_period=26)

# Risk Manager
risk_manager = RiskManager(RiskLimits(
    daily_max_loss=-0.05,  # -5% в день
    max_leverage=5,
    per_trade_risk=0.01    # 1% на сделку
))
```

## 📈 Мониторинг

### Streamlit Dashboard
- 📊 Живые графики цен
- 📈 Funding rate история
- 💰 Статистика PnL
- 🔔 Алерты и уведомления

### Telegram бот
- 📱 Уведомления о сделках
- 📊 Ежедневные отчеты
- ⚠️ Алерты о рисках

## 🧪 Тестирование

### Backtesting
```python
from src.backtest.engine import Backtester

backtester = Backtester()
result = backtester.run(signals, prices)
print(f"CAGR: {result.cagr:.2%}")
print(f"Sharpe: {result.sharpe:.2f}")
print(f"Max DD: {result.max_drawdown:.2%}")
```

### Paper Trading
```python
# Включите testnet режим
settings.use_testnet = True
```

## 🛡️ Безопасность

- 🔐 API ключи в .env файлах
- 🚫 IP ограничения в Binance
- ⚠️ Автоматическое отключение при подозрительной активности
- 📊 Лимиты убытков и экспозиции

## 📚 API Документация

### Market Connector
```python
client = BinanceFuturesClient()

# Публичные данные
klines = client.klines("BTCUSDT", "1h", 100)
funding = client.funding_rate("BTCUSDT")
open_interest = client.open_interest("BTCUSDT")

# Приватные операции
account = client.account()
positions = client.position_info("BTCUSDT")
order = client.order("BTCUSDT", "BUY", "MARKET", quantity=0.001)
```

### Strategy Engine
```python
# Создание стратегии
class MyStrategy(BaseStrategy):
    def generate(self, market_state):
        # Ваша логика
        return [Signal(symbol="BTCUSDT", side="BUY", strength=0.8)]

# Регистрация
engine = StrategyEngine()
engine.register(MyStrategy())
```

## 🚀 Развертывание

### Production
```bash
# Соберите Docker образ
docker build -t ai-trading-bot .

# Запустите в production
docker run -d --name trading-bot \
  --env-file .env \
  ai-trading-bot
```

### Мониторинг
```bash
# Логи
docker logs -f trading-bot

# Метрики
docker stats trading-bot
```

## 🤝 Вклад в проект

1. Fork репозитория
2. Создайте feature branch
3. Внесите изменения
4. Создайте Pull Request

## 📄 Лицензия

MIT License - см. файл LICENSE

## ⚠️ Отказ от ответственности

Торговля криптовалютами связана с высокими рисками. Используйте на свой страх и риск. Авторы не несут ответственности за возможные убытки.

---

**Удачной торговли! 🚀📈**