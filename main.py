"""
Точка входа: быстрая проверка каркаса системы по ТЗ.
"""
from src.market.connector import BinanceFuturesClient
from src.utils.logger import get_logger
from src.db.init_db import create_tables
from src.db.database import SessionLocal
from src.data.collector import DataCollector


log = get_logger("main")


def main():
    client = BinanceFuturesClient()
    try:
        pong = client.ping()
        log.info("Ping OK: %s", pong)
    except Exception as e:
        log.error("Ping failed: %s", e)
        return

    # Создаем таблицы (если не созданы)
    create_tables()

    # Пример: загрузить свечи и funding для BTCUSDT
    collector = DataCollector(client)
    with SessionLocal() as db:
        kl = collector.collect_klines("BTCUSDT", interval="1m", limit=50)
        collector.save_klines(db, "BTCUSDT", kl)
        log.info("Сохранено свечей: %d", len(kl))

        fr = collector.collect_funding_rate("BTCUSDT")
        collector.save_funding(db, "BTCUSDT", fr)
        log.info("Сохранен funding: %s", bool(fr))


if __name__ == "__main__":
    main()


