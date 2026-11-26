"""Reusable, dependency-light indicator helpers for the sample strategy."""

from __future__ import annotations

import pandas as pd


def sma(series: pd.Series, period: int) -> pd.Series:
    """Return a simple moving average; values are NaN during warm-up."""
    if period < 1:
        raise ValueError("period must be at least 1")
    return series.astype(float).rolling(window=period, min_periods=period).mean()


def rsi(series: pd.Series, period: int = 14) -> pd.Series:
    """Return a basic Wilder-style RSI series."""
    if period < 1:
        raise ValueError("period must be at least 1")
    delta = series.astype(float).diff()
    gains = delta.clip(lower=0)
    losses = -delta.clip(upper=0)
    avg_gain = gains.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()
    avg_loss = losses.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()
    relative_strength = avg_gain / avg_loss.where(avg_loss != 0)
    result = 100 - (100 / (1 + relative_strength))
    return result.mask((avg_loss == 0) & (avg_gain > 0), 100.0)
