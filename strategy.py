"""Example moving-average crossover strategy; signals are not trade instructions."""

from __future__ import annotations

import pandas as pd

from indicators import sma


def generate_signals(
    bars: pd.DataFrame, fast_period: int = 10, slow_period: int = 30
) -> pd.DataFrame:
    """Return bars with moving averages and boolean entry/exit signal columns.

    Required input column: ``close``. Signals indicate a crossover on the
    current bar; consumers should execute no earlier than the next bar.
    """
    if "close" not in bars.columns:
        raise ValueError("bars must contain a 'close' column")
    if fast_period >= slow_period:
        raise ValueError("fast_period must be less than slow_period")

    result = bars.copy()
    result["fast_sma"] = sma(result["close"], fast_period)
    result["slow_sma"] = sma(result["close"], slow_period)
    above = result["fast_sma"] > result["slow_sma"]
    was_above = above.shift(1, fill_value=False)
    result["entry_signal"] = (above & ~was_above).fillna(False)
    result["exit_signal"] = (~above & was_above).fillna(False)
    return result
