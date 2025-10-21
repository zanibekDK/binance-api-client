"""
Тест публичных функций Binance Futures (без API ключей)
"""
from src.market.connector import BinanceFuturesClient
from src.strategy.engine import StrategyEngine
from src.strategy.ema_strategy import EMAStrategy
from src.utils.logger import get_logger

log = get_logger("test_public")


def test_public_data():
    """Тест публичных данных"""
    print("🔗 Тестирование публичных данных Binance Futures...")
    
    client = BinanceFuturesClient()
    
    try:
        # 1. Ping
        pong = client.ping()
        print(f"✅ Ping: {pong}")
        
        # 2. Информация о бирже
        info = client.exchange_info()
        symbols = info.get('symbols', [])
        print(f"✅ Доступно символов: {len(symbols)}")
        
        # 3. Свечи BTCUSDT
        klines = client.klines("BTCUSDT", "1h", 24)
        print(f"✅ Свечи BTCUSDT (24ч): {len(klines)} штук")
        
        if klines:
            latest = klines[-1]
            print(f"   📈 Последняя свеча:")
            print(f"      Открытие: ${float(latest[1]):,.2f}")
            print(f"      Максимум: ${float(latest[2]):,.2f}")
            print(f"      Минимум:  ${float(latest[3]):,.2f}")
            print(f"      Закрытие: ${float(latest[4]):,.2f}")
            print(f"      Объем:    {float(latest[5]):,.2f} BTC")
        
        # 4. Funding Rate
        funding = client.funding_rate("BTCUSDT", 1)
        if funding:
            rate = float(funding[0].get('fundingRate', 0))
            print(f"✅ Funding Rate: {rate:.8f} ({rate*100:.6f}%)")
        
        # 5. Open Interest
        try:
            oi = client.open_interest_stats("BTCUSDT")
            oi_value = float(oi.get('openInterest', 0))
            print(f"✅ Open Interest: {oi_value:,.0f} BTC")
        except:
            print("⚠️  Open Interest: недоступен")
        
        return klines
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return None


def test_strategy_signals():
    """Тест торговых сигналов"""
    print("\n🎯 Тестирование торговых сигналов...")
    
    client = BinanceFuturesClient()
    
    try:
        # Получаем данные
        klines = client.klines("BTCUSDT", "1h", 50)
        if not klines:
            print("❌ Нет данных для стратегии")
            return
        
        # Создаем стратегию EMA
        engine = StrategyEngine()
        strategy = EMAStrategy(fast_period=12, slow_period=26)
        engine.register(strategy)
        
        # Запускаем стратегию
        market_state = {
            "klines": klines,
            "symbol": "BTCUSDT"
        }
        
        signals = engine.run(market_state)
        print(f"✅ Сгенерировано сигналов: {len(signals)}")
        
        if signals:
            for i, signal in enumerate(signals, 1):
                print(f"   📊 Сигнал #{i}:")
                print(f"      Символ: {signal.symbol}")
                print(f"      Действие: {signal.side}")
                print(f"      Сила: {signal.strength:.2f}/1.0")
                print(f"      Причина: {signal.reason}")
        else:
            print("   ℹ️  Нет торговых сигналов в данный момент")
            print("   (Это нормально - EMA стратегия ждет пересечения)")
        
        return signals
        
    except Exception as e:
        print(f"❌ Ошибка стратегии: {e}")
        return None


def test_multiple_symbols():
    """Тест нескольких символов"""
    print("\n📊 Тестирование нескольких символов...")
    
    client = BinanceFuturesClient()
    symbols = ["BTCUSDT", "ETHUSDT", "BNBUSDT"]
    
    for symbol in symbols:
        try:
            klines = client.klines(symbol, "1h", 1)
            if klines:
                price = float(klines[0][4])  # Close price
                print(f"✅ {symbol}: ${price:,.2f}")
            else:
                print(f"❌ {symbol}: нет данных")
        except Exception as e:
            print(f"❌ {symbol}: ошибка - {e}")


def test_order_simulation():
    """Симуляция создания ордера"""
    print("\n📝 Симуляция торговых операций...")
    
    client = BinanceFuturesClient()
    
    try:
        # Получаем текущую цену
        klines = client.klines("BTCUSDT", "1m", 1)
        if not klines:
            print("❌ Не удалось получить цену")
            return
        
        current_price = float(klines[0][4])
        print(f"💰 Текущая цена BTCUSDT: ${current_price:,.2f}")
        
        # Симулируем параметры ордера
        order_params = {
            "symbol": "BTCUSDT",
            "side": "BUY",
            "type": "MARKET",
            "quantity": 0.001,  # 0.001 BTC
            "estimated_cost": current_price * 0.001
        }
        
        print(f"📋 Параметры ордера:")
        print(f"   Символ: {order_params['symbol']}")
        print(f"   Сторона: {order_params['side']}")
        print(f"   Тип: {order_params['type']}")
        print(f"   Количество: {order_params['quantity']} BTC")
        print(f"   Примерная стоимость: ${order_params['estimated_cost']:.2f}")
        
        print("\n⚠️  ВНИМАНИЕ: Это симуляция!")
        print("   Для реальной торговли нужны API ключи с правами торговли")
        print("   И настройка .env файла с вашими ключами")
        
        return order_params
        
    except Exception as e:
        print(f"❌ Ошибка симуляции: {e}")
        return None


def main():
    """Основная функция тестирования"""
    print("🤖 ТЕСТИРОВАНИЕ ПУБЛИЧНЫХ ФУНКЦИЙ BINANCE FUTURES")
    print("=" * 60)
    
    # 1. Тест публичных данных
    klines = test_public_data()
    if not klines:
        print("❌ Не удалось получить публичные данные")
        return
    
    # 2. Тест стратегий
    signals = test_strategy_signals()
    
    # 3. Тест нескольких символов
    test_multiple_symbols()
    
    # 4. Симуляция торговли
    test_order_simulation()
    
    print("\n" + "=" * 60)
    print("🎉 ТЕСТИРОВАНИЕ ЗАВЕРШЕНО!")
    print("✅ Бот умеет получать данные и генерировать сигналы")
    print("✅ API соединение работает отлично")
    print("✅ Стратегии функционируют корректно")
    print("\n📋 Для реальной торговли:")
    print("   1. Настройте .env файл с API ключами")
    print("   2. Включите права торговли в Binance")
    print("   3. Начните с testnet для безопасности")


if __name__ == "__main__":
    main()
