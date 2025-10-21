"""
Инициализация подключения к БД (SQLAlchemy) и базовые утилиты.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.config.settings import settings


engine = create_engine(settings.db_url, pool_pre_ping=True, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


