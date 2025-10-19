"""
Примеры использования Binance API
"""
from binance_client import BinanceClient, BinanceAPIError
import json
from datetime import datetime, timedelta

def main():
    """Основная функция с примерами использования"""
    
    # Создаем клиент
    client = BinanceClient()
    
    print("=== ПРИМЕРЫ ИСПОЛЬЗОВАНИЯ BINANCE API ===\n")
    
    try:
        # 1. Проверка соединения
        print("1. Проверка соединения с сервером...")
        server_time = client.get_server_time()
        print(f"Время сервера: {datetime.fromtimestamp(server_time['serverTime']/1000)}")
        
        # 2. Получение информации о торговых парах
        print("\n2. Получение информации о торговых парах...")
        exchange_info = client.get_exchange_info()
        print(f"Количество торговых пар: {len(exchange_info['symbols'])}")
        
        # 3. Получение текущих цен
        print("\n3. Получение текущих цен...")
        btc_price = client.get_ticker_price('BTCUSDT')
        print(f"Цена BTC/USDT: ${btc_price['price']}")
        
        # 4. Получение статистики за 24 часа
        print("\n4. Статистика BTC за 24 часа...")
        btc_24hr = client.get_24hr_ticker('BTCUSDT')
        print(f"Изменение за 24ч: {btc_24hr['priceChangePercent']}%")
        print(f"Объем торгов: {btc_24hr['volume']} BTC")
        
        # 5. Получение исторических данных
        print("\n5. Получение исторических данных (последние 10 свечей)...")
        klines = client.get_klines('BTCUSDT', '1h', limit=10)
        print("Последние 10 часовых свечей:")
        for kline in klines[-5:]:  # Показываем только последние 5
            timestamp = datetime.fromtimestamp(kline[0]/1000)
            open_price = float(kline[1])
            high_price = float(kline[2])
            low_price = float(kline[3])
            close_price = float(kline[4])
            volume = float(kline[5])
            print(f"  {timestamp}: O:{open_price:.2f} H:{high_price:.2f} L:{low_price:.2f} C:{close_price:.2f} V:{volume:.2f}")
        
        # 6. Получение информации об аккаунте (требует API ключи)
        print("\n6. Получение информации об аккаунте...")
        try:
            account_info = client.get_account_info()
            print(f"Статус аккаунта: {account_info['accountType']}")
            print(f"Права торговли: {account_info['permissions']}")
            
            # Показываем балансы (только ненулевые)
            balances = client.get_balance()
            non_zero_balances = [b for b in balances if float(b['free']) > 0 or float(b['locked']) > 0]
            
            if non_zero_balances:
                print("Ненулевые балансы:")
                for balance in non_zero_balances[:5]:  # Показываем первые 5
                    free = float(balance['free'])
                    locked = float(balance['locked'])
                    total = free + locked
                    if total > 0:
                        print(f"  {balance['asset']}: {total:.8f} (свободно: {free:.8f}, заблокировано: {locked:.8f})")
            else:
                print("Нет ненулевых балансов")
                
        except BinanceAPIError as e:
            print(f"Ошибка при получении информации об аккаунте: {e}")
            print("Возможно, API ключи неверные или недостаточно прав")
        
        # 7. Получение открытых ордеров
        print("\n7. Получение открытых ордеров...")
        try:
            open_orders = client.get_open_orders()
            if open_orders:
                print(f"Количество открытых ордеров: {len(open_orders)}")
                for order in open_orders[:3]:  # Показываем первые 3
                    print(f"  {order['symbol']}: {order['side']} {order['origQty']} @ {order['price']}")
            else:
                print("Нет открытых ордеров")
        except BinanceAPIError as e:
            print(f"Ошибка при получении ордеров: {e}")
        
        # 8. Получение истории ордеров
        print("\n8. Получение истории ордеров...")
        try:
            order_history = client.get_order_history(limit=5)
            if order_history:
                print(f"Последние {len(order_history)} ордеров:")
                for order in order_history[:3]:  # Показываем первые 3
                    status = order['status']
                    side = order['side']
                    symbol = order['symbol']
                    quantity = order['origQty']
                    price = order.get('price', 'MARKET')
                    print(f"  {symbol}: {side} {quantity} @ {price} - {status}")
            else:
                print("Нет истории ордеров")
        except BinanceAPIError as e:
            print(f"Ошибка при получении истории ордеров: {e}")
        
        # 9. Информация о торговой паре
        print("\n9. Информация о торговой паре BTCUSDT...")
        symbol_info = client.get_symbol_info('BTCUSDT')
        if symbol_info:
            print(f"Статус: {symbol_info['status']}")
            print(f"Базовый актив: {symbol_info['baseAsset']}")
            print(f"Котируемый актив: {symbol_info['quoteAsset']}")
            
            # Показываем фильтры
            for filter_info in symbol_info['filters']:
                if filter_info['filterType'] == 'LOT_SIZE':
                    print(f"Минимальное количество: {filter_info['minQty']}")
                    print(f"Шаг количества: {filter_info['stepSize']}")
                elif filter_info['filterType'] == 'PRICE_FILTER':
                    print(f"Минимальная цена: {filter_info['minPrice']}")
                    print(f"Максимальная цена: {filter_info['maxPrice']}")
                    print(f"Шаг цены: {filter_info['tickSize']}")
        
        print("\n=== ПРИМЕРЫ ЗАВЕРШЕНЫ ===")
        
    except BinanceAPIError as e:
        print(f"Ошибка API: {e}")
    except Exception as e:
        print(f"Общая ошибка: {e}")

def example_trading():
    """Пример торговых операций (ОСТОРОЖНО! Реальные деньги!)"""
    print("\n=== ПРИМЕР ТОРГОВЫХ ОПЕРАЦИЙ ===")
    print("ВНИМАНИЕ: Эти операции используют реальные деньги!")
    print("Убедитесь, что вы понимаете риски перед выполнением.")
    
    # Раскомментируйте для реальной торговли
    """
    client = BinanceClient()
    
    try:
        # Пример создания лимитного ордера на покупку
        # symbol = 'BTCUSDT'
        # quantity = 0.001  # Очень маленькое количество для безопасности
        # price = 30000     # Цена ниже текущей рыночной
        
        # order = client.create_order(
        #     symbol=symbol,
        #     side='BUY',
        #     order_type='LIMIT',
        #     quantity=quantity,
        #     price=price,
        #     time_in_force='GTC'
        # )
        # print(f"Ордер создан: {order}")
        
        # # Отмена ордера
        # cancel_result = client.cancel_order(symbol, order['orderId'])
        # print(f"Ордер отменен: {cancel_result}")
        
        pass
        
    except BinanceAPIError as e:
        print(f"Ошибка торговли: {e}")
    """

if __name__ == "__main__":
    main()
    example_trading()

