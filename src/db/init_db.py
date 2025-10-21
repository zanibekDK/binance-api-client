"""
Создание таблиц в БД.
"""
from sqlalchemy import text

from src.db.database import engine
from src.db.models import Base


def create_tables():
    # Создаем базовые таблицы ORM
    Base.metadata.create_all(bind=engine)

    # Для TimescaleDB при необходимости можно добавить hypertable
    with engine.begin() as conn:
        try:
            conn.execute(text("SELECT create_hypertable('ohlcv', 'open_time', if_not_exists => TRUE);"))
        except Exception:
            pass
        try:
            conn.execute(text("SELECT create_hypertable('funding_rate', 'time', if_not_exists => TRUE);"))
        except Exception:
            pass
        try:
            conn.execute(text("SELECT create_hypertable('open_interest', 'time', if_not_exists => TRUE);"))
        except Exception:
            pass


if __name__ == "__main__":
    create_tables()


