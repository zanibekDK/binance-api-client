"""
Risk Manager: размер позиции по ATR, стоп/тейк, дневные лимиты, экспозиция.
"""
from dataclasses import dataclass


@dataclass
class RiskLimits:
    daily_max_loss: float = -0.05  # -5%
    max_leverage: int = 5
    per_trade_risk: float = 0.01   # 1% от депозита


class RiskManager:
    def __init__(self, limits: RiskLimits | None = None):
        self.limits = limits or RiskLimits()

    def position_size_by_atr(self, balance_usdt: float, atr: float, risk_fraction: float | None = None) -> float:
        risk_fraction = risk_fraction if risk_fraction is not None else self.limits.per_trade_risk
        if atr <= 0:
            return 0.0
        risk_amount = balance_usdt * risk_fraction
        qty = risk_amount / atr
        return max(qty, 0.0)


