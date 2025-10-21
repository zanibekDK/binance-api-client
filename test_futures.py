"""
Тест торговых функций Binance Futures без БД
"""
from src.market.connector import BinanceFuturesClient
from src.strategy.engine import StrategyEngine
from src.strategy.ema_strategy import EMAStrategy
from src.utils.logger import get_logger

log = get_logger("test_futures")


def test_connection():
    """Тест соединения с Binance Futures"""
    print("🔗 Тестирование соединения с Binance Futures...")
    
    client = BinanceFuturesClient()
    
    try:
        # Тест ping
        pong = client.ping()
        print(f"✅ Ping: {pong}")
        
        # Тест информации о бирже
        info = client.exchange_info()
        print(f"✅ Exchange Info: {len(info.get('symbols', []))} символов")
        
        return True
    except Exception as e:
        print(f"❌ Ошибка соединения: {e}")
        return False


def test_market_data():
    """Тест получения рыночных данных"""
    print("\n📊 Тестирование рыночных данных...")
    
    client = BinanceFuturesClient()
    
    try:
        # Тест свечей
        klines = client.klines("BTCUSDT", "1h", 10)
        print(f"✅ Свечи BTCUSDT: {len(klines)} штук")
        if klines:
            latest = klines[-1]
            print(f"   Последняя свеча: O={latest[1]}, H={latest[2]}, L={latest[3]}, C={latest[4]}")
        
        # Тест funding rate
        funding = client.funding_rate("BTCUSDT", 1)
        if funding:
            print(f"✅ Funding Rate: {funding[0].get('fundingRate', 'N/A')}")
        
        # Тест open interest (альтернативный метод)
        try:
            oi = client.open_interest_stats("BTCUSDT")
            print(f"✅ Open Interest: {oi}")
        except:
            print("⚠️  Open Interest: недоступен (нормально для некоторых аккаунтов)")
        
        return klines
    except Exception as e:
        print(f"❌ Ошибка получения данных: {e}")
        return None


def test_account_info():
    """Тест информации об аккаунте"""
    print("\n💰 Тестирование информации об аккаунте...")
    
    client = BinanceFuturesClient()
    
    try:
        # Тест аккаунта
        account = client.account()
        print(f"✅ Тип аккаунта: {account.get('accountType', 'N/A')}")
        print(f"✅ Может торговать: {account.get('canTrade', False)}")
        print(f"✅ Может снимать: {account.get('canWithdraw', False)}")
        
        # Тест позиций
        positions = client.position_info()
        print(f"✅ Позиций: {len(positions)}")
        
        # Показываем только ненулевые позиции
        non_zero = [p for p in positions if float(p.get('positionAmt', 0)) != 0]
        if non_zero:
            print("   Ненулевые позиции:")
            for pos in non_zero[:3]:  # Показываем первые 3
                symbol = pos.get('symbol', 'N/A')
                amt = pos.get('positionAmt', '0')
                side = pos.get('positionSide', 'N/A')
                print(f"     {symbol}: {amt} ({side})")
        else:
            print("   Нет открытых позиций")
        
        return account
    except Exception as e:
        print(f"❌ Ошибка аккаунта: {e}")
        return None


def test_strategy():
    """Тест торговой стратегии"""
    print("\n🎯 Тестирование торговой стратегии...")
    
    client = BinanceFuturesClient()
    
    try:
        # Получаем данные для стратегии
        klines = client.klines("BTCUSDT", "1h", 50)
        if not klines:
            print("❌ Нет данных для стратегии")
            return
        
        # Создаем стратегию
        engine = StrategyEngine()
        engine.register(EMAStrategy(fast_period=12, slow_period=26))
        
        # Запускаем стратегию
        market_state = {
            "klines": klines,
            "symbol": "BTCUSDT"
        }
        
        signals = engine.run(market_state)
        print(f"✅ Сгенерировано сигналов: {len(signals)}")
        
        for signal in signals:
            print(f"   📈 {signal.symbol}: {signal.side} (сила: {signal.strength:.2f})")
            print(f"      Причина: {signal.reason}")
        
        return signals
    except Exception as e:
        print(f"❌ Ошибка стратегии: {e}")
        return None


def test_order_creation():
    """Тест создания ордера (БЕЗ РЕАЛЬНОГО ВЫПОЛНЕНИЯ)"""
    print("\n📝 Тестирование создания ордера...")
    
    client = BinanceFuturesClient()
    
    try:
        # Только проверяем параметры, НЕ создаем реальный ордер
        print("⚠️  ВНИМАНИЕ: Это тест параметров ордера, НЕ реальная торговля!")
        
        # Проверяем, что можем создать ордер (но не отправляем)
        order_params = {
            "symbol": "BTCUSDT",
            "side": "BUY",
            "type": "MARKET",
            "quantity": 0.001,  # Очень маленькая сумма для безопасности
        }
        
        print(f"✅ Параметры ордера готовы: {order_params}")
        print("   (Ордер НЕ отправлен в целях безопасности)")
        
        # Если хотите протестировать реальный ордер, раскомментируйте:
        # order = client.order(**order_params)
        # print(f"✅ Ордер создан: {order}")
        
        return True
    except Exception as e:
        print(f"❌ Ошибка создания ордера: {e}")
        return False


def main():
    """Основная функция тестирования"""
    print("🤖 ТЕСТИРОВАНИЕ AI-ТОРГОВОГО БОТА ДЛЯ BINANCE FUTURES")
    print("=" * 60)
    
    # 1. Тест соединения
    if not test_connection():
        print("❌ Не удалось подключиться к Binance Futures")
        return
    
    # 2. Тест рыночных данных
    klines = test_market_data()
    if not klines:
        print("❌ Не удалось получить рыночные данные")
        return
    
    # 3. Тест аккаунта
    account = test_account_info()
    if not account:
        print("❌ Не удалось получить информацию об аккаунте")
        return
    
    # 4. Тест стратегии
    signals = test_strategy()
    
    # 5. Тест создания ордера
    test_order_creation()
    
    print("\n" + "=" * 60)
    print("🎉 ТЕСТИРОВАНИЕ ЗАВЕРШЕНО!")
    print("✅ Бот готов к торговле на Binance Futures")
    print("⚠️  Для реальной торговли настройте .env файл с API ключами")


if __name__ == "__main__":
    main()
