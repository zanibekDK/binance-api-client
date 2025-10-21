"""
Настройки проекта и загрузка переменных окружения.
"""
from dataclasses import dataclass
import os


@dataclass
class AppSettings:
    binance_api_key: str = os.getenv("BINANCE_API_KEY", "")
    binance_api_secret: str = os.getenv("BINANCE_API_SECRET", "")
    use_testnet: bool = os.getenv("BINANCE_USE_TESTNET", "true").lower() == "true"
    # Futures
    futures_base_url: str = os.getenv("BINANCE_FUTURES_BASE", "https://fapi.binance.com")
    futures_testnet_url: str = os.getenv("BINANCE_FUTURES_TESTNET", "https://testnet.binancefuture.com")

    # DB
    db_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://postgres:postgres@localhost:5432/trading",
    )

    # News/NLP
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    telegram_bot_token: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    telegram_chat_id: str = os.getenv("TELEGRAM_CHAT_ID", "")


settings = AppSettings()


