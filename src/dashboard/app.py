"""
Streamlit Dashboard для мониторинга торгового бота.
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time

from src.db.database import SessionLocal
from src.db.models import OHLCV, FundingRate
from src.utils.logger import get_logger

log = get_logger("dashboard")


def load_klines(symbol: str = "BTCUSDT", limit: int = 100):
    """Загружает свечи из БД"""
    with SessionLocal() as db:
        klines = db.query(OHLCV).filter(
            OHLCV.symbol == symbol
        ).order_by(OHLCV.open_time.desc()).limit(limit).all()
        return klines


def load_funding(symbol: str = "BTCUSDT", limit: int = 50):
    """Загружает funding rate из БД"""
    with SessionLocal() as db:
        funding = db.query(FundingRate).filter(
            FundingRate.symbol == symbol
        ).order_by(FundingRate.time.desc()).limit(limit).all()
        return funding


def create_candlestick_chart(klines):
    """Создает свечной график"""
    if not klines:
        return go.Figure()
    
    df = pd.DataFrame([{
        'time': datetime.fromtimestamp(k.open_time / 1000),
        'open': k.open,
        'high': k.high,
        'low': k.low,
        'close': k.close,
        'volume': k.volume
    } for k in reversed(klines)])
    
    fig = go.Figure(data=go.Candlestick(
        x=df['time'],
        open=df['open'],
        high=df['high'],
        low=df['low'],
        close=df['close'],
        name="BTCUSDT"
    ))
    
    fig.update_layout(
        title="BTCUSDT Price Chart",
        xaxis_title="Time",
        yaxis_title="Price (USDT)",
        height=600
    )
    
    return fig


def main():
    st.set_page_config(
        page_title="AI Trading Bot Dashboard",
        page_icon="🤖",
        layout="wide"
    )
    
    st.title("🤖 AI Trading Bot Dashboard")
    st.markdown("---")
    
    # Боковая панель
    st.sidebar.header("Настройки")
    symbol = st.sidebar.selectbox("Символ", ["BTCUSDT", "ETHUSDT", "BNBUSDT"])
    auto_refresh = st.sidebar.checkbox("Автообновление", value=True)
    refresh_interval = st.sidebar.slider("Интервал (сек)", 5, 60, 10)
    
    # Основной контент
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("📈 График цены")
        klines = load_klines(symbol)
        if klines:
            fig = create_candlestick_chart(klines)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Нет данных для отображения")
    
    with col2:
        st.header("📊 Статистика")
        
        if klines:
            latest_price = klines[0].close
            st.metric("Текущая цена", f"${latest_price:.2f}")
            
            # Простая статистика
            prices = [k.close for k in klines]
            price_change = ((prices[0] - prices[-1]) / prices[-1]) * 100
            st.metric("Изменение", f"{price_change:.2f}%")
        
        st.header("💰 Funding Rate")
        funding_data = load_funding(symbol)
        if funding_data:
            latest_funding = funding_data[0].rate
            st.metric("Текущий funding", f"{latest_funding:.6f}")
            
            # График funding rate
            df_funding = pd.DataFrame([{
                'time': datetime.fromtimestamp(f.time / 1000),
                'rate': f.rate
            } for f in reversed(funding_data)])
            
            fig_funding = go.Figure(data=go.Scatter(
                x=df_funding['time'],
                y=df_funding['rate'],
                mode='lines+markers',
                name='Funding Rate'
            ))
            
            fig_funding.update_layout(
                title="Funding Rate History",
                xaxis_title="Time",
                yaxis_title="Rate",
                height=300
            )
            
            st.plotly_chart(fig_funding, use_container_width=True)
        else:
            st.warning("Нет данных funding rate")
    
    # Логи и статус
    st.header("📋 Статус системы")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Статус", "🟢 Активен")
    with col2:
        st.metric("Последнее обновление", datetime.now().strftime("%H:%M:%S"))
    with col3:
        st.metric("Символов в БД", len(klines) if klines else 0)
    
    # Автообновление
    if auto_refresh:
        time.sleep(refresh_interval)
        st.rerun()


if __name__ == "__main__":
    main()
