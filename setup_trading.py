"""
Настройка безопасной торговли - ПОШАГОВАЯ ИНСТРУКЦИЯ
"""
import os
from src.config.settings import settings
from src.utils.logger import get_logger

log = get_logger("setup_trading")


def check_environment():
    """Проверка настроек окружения"""
    print("🔍 ПРОВЕРКА НАСТРОЕК ТОРГОВЛИ")
    print("=" * 50)
    
    # 1. Проверяем API ключи
    api_key = settings.binance_api_key
    api_secret = settings.binance_api_secret
    
    if not api_key or not api_secret:
        print("❌ API ключи не настроены!")
        print("   Создайте .env файл с вашими ключами")
        return False
    
    print(f"✅ API ключ: {api_key[:8]}...")
    print(f"✅ API секрет: {api_secret[:8]}...")
    
    # 2. Проверяем режим
    testnet = settings.use_testnet
    print(f"✅ Режим: {'TESTNET' if testnet else 'LIVE (ОПАСНО!)'}")
    
    if not testnet:
        print("⚠️  ВНИМАНИЕ: Вы в LIVE режиме!")
        print("   Это означает торговлю РЕАЛЬНЫМИ деньгами!")
        return False
    
    print("✅ Безопасный TESTNET режим активен")
    return True


def setup_testnet():
    """Настройка testnet торговли"""
    print("\n🧪 НАСТРОЙКА TESTNET ТОРГОВЛИ")
    print("=" * 50)
    
    print("1. Перейдите на: https://testnet.binancefuture.com/")
    print("2. Войдите в аккаунт (или создайте новый)")
    print("3. Перейдите в API Management")
    print("4. Создайте новый API ключ")
    print("5. Включите права: 'Enable Futures'")
    print("6. НЕ включайте 'Enable Withdrawals' (безопасность)")
    
    print("\n📝 Обновите .env файл:")
    print("BINANCE_API_KEY=ваш_testnet_ключ")
    print("BINANCE_API_SECRET=ваш_testnet_секрет")
    print("BINANCE_USE_TESTNET=true")
    
    return True


def test_trading_permissions():
    """Тест торговых прав"""
    print("\n🔐 ТЕСТИРОВАНИЕ ТОРГОВЫХ ПРАВ")
    print("=" * 50)
    
    from src.market.connector import BinanceFuturesClient
    
    try:
        client = BinanceFuturesClient()
        
        # Тест аккаунта
        account = client.account()
        can_trade = account.get('canTrade', False)
        
        print(f"✅ Может торговать: {can_trade}")
        
        if can_trade:
            print("✅ Торговые права активны")
            
            # Тест баланса
            balances = client.get_balance()
            usdt_balance = None
            for balance in balances:
                if balance['asset'] == 'USDT':
                    usdt_balance = float(balance['free'])
                    break
            
            if usdt_balance:
                print(f"✅ USDT баланс: {usdt_balance:.2f}")
            else:
                print("⚠️  USDT баланс не найден")
            
            return True
        else:
            print("❌ Торговые права не активны!")
            print("   Включите 'Enable Futures' в API настройках")
            return False
            
    except Exception as e:
        print(f"❌ Ошибка проверки прав: {e}")
        return False


def create_safe_trading_script():
    """Создание безопасного торгового скрипта"""
    print("\n🛡️ СОЗДАНИЕ БЕЗОПАСНОГО ТОРГОВОГО СКРИПТА")
    print("=" * 50)
    
    script_content = '''
"""
БЕЗОПАСНАЯ ТОРГОВЛЯ - ТОЛЬКО TESTNET!
"""
from src.market.connector import BinanceFuturesClient
from src.strategy.engine import StrategyEngine
from src.strategy.ema_strategy import EMAStrategy
from src.utils.logger import get_logger

log = get_logger("safe_trading")


def safe_trade():
    """Безопасная торговля с проверками"""
    
    # 1. Проверяем, что мы в testnet
    from src.config.settings import settings
    if not settings.use_testnet:
        log.error("❌ ОШИБКА: Вы не в testnet режиме!")
        log.error("   Это опасно! Торговля реальными деньгами!")
        return False
    
    log.info("✅ Testnet режим активен - безопасно")
    
    # 2. Создаем клиент
    client = BinanceFuturesClient()
    
    try:
        # 3. Проверяем аккаунт
        account = client.account()
        if not account.get('canTrade', False):
            log.error("❌ Нет прав на торговлю")
            return False
        
        log.info("✅ Торговые права активны")
        
        # 4. Получаем данные
        klines = client.klines("BTCUSDT", "1h", 50)
        if not klines:
            log.error("❌ Нет данных")
            return False
        
        # 5. Запускаем стратегию
        engine = StrategyEngine()
        engine.register(EMAStrategy(fast_period=12, slow_period=26))
        
        market_state = {"klines": klines, "symbol": "BTCUSDT"}
        signals = engine.run(market_state)
        
        if signals:
            log.info(f"📈 Получено {len(signals)} сигналов")
            
            # 6. БЕЗОПАСНОЕ создание ордера (только testnet!)
            for signal in signals:
                if signal.side == "BUY":
                    # Очень маленький ордер для тестирования
                    order = client.order(
                        symbol=signal.symbol,
                        side=signal.side,
                        type_="MARKET",
                        quantity=0.001,  # 0.001 BTC
                        reduce_only=False
                    )
                    log.info(f"✅ Ордер создан: {order}")
                elif signal.side == "SELL":
                    # Только закрытие позиций
                    order = client.order(
                        symbol=signal.symbol,
                        side=signal.side,
                        type_="MARKET",
                        quantity=0.001,
                        reduce_only=True  # Только закрытие
                    )
                    log.info(f"✅ Ордер закрытия создан: {order}")
        else:
            log.info("ℹ️  Нет торговых сигналов")
        
        return True
        
    except Exception as e:
        log.error(f"❌ Ошибка торговли: {e}")
        return False


if __name__ == "__main__":
    print("🛡️ БЕЗОПАСНАЯ ТОРГОВЛЯ (ТОЛЬКО TESTNET)")
    print("=" * 50)
    
    if safe_trade():
        print("✅ Торговля завершена успешно")
    else:
        print("❌ Торговля не удалась")
'''
    
    with open("safe_trading.py", "w", encoding="utf-8") as f:
        f.write(script_content)
    
    print("✅ Создан файл safe_trading.py")
    print("   Запустите: python safe_trading.py")
    
    return True


def main():
    """Основная функция настройки"""
    print("🛡️ НАСТРОЙКА БЕЗОПАСНОЙ ТОРГОВЛИ")
    print("=" * 60)
    
    # 1. Проверяем окружение
    if not check_environment():
        print("\n❌ Настройте .env файл сначала!")
        return
    
    # 2. Настраиваем testnet
    setup_testnet()
    
    # 3. Тестируем права
    if test_trading_permissions():
        print("\n✅ Торговые права работают!")
    else:
        print("\n❌ Настройте торговые права в Binance")
        return
    
    # 4. Создаем безопасный скрипт
    create_safe_trading_script()
    
    print("\n" + "=" * 60)
    print("🎯 ГОТОВО К БЕЗОПАСНОЙ ТОРГОВЛЕ!")
    print("✅ Testnet настроен")
    print("✅ Торговые права активны")
    print("✅ Безопасный скрипт создан")
    print("\n⚠️  ВАЖНО:")
    print("   1. Торгуйте ТОЛЬКО на testnet сначала")
    print("   2. Проверьте все функции")
    print("   3. Только потом переходите на live")


if __name__ == "__main__":
    main()
