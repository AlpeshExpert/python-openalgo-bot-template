"""Small educational backtest using synthetic close prices."""

from __future__ import annotations

import numpy as np
import pandas as pd

from strategy import generate_signals


def run_backtest(bars: pd.DataFrame) -> pd.DataFrame:
    """Calculate a simple long-only strategy return series.

    The crossover position is shifted one bar, so a signal from a completed
    candle can only affect the following candle's return. Fees and slippage
    are not modeled; results are illustrative, not investment advice.
    """
    signals = generate_signals(bars)
    position = (signals["fast_sma"] > signals["slow_sma"]).astype(float)
    signals["strategy_return"] = position.shift(1, fill_value=0) * signals["close"].pct_change().fillna(0)
    signals["equity_curve"] = (1 + signals["strategy_return"]).cumprod()
    return signals


def main() -> None:
    rng = np.random.default_rng(7)
    close = 100 * np.cumprod(1 + rng.normal(0.0003, 0.01, 500))
    result = run_backtest(pd.DataFrame({"close": close}))
    total_return = result["equity_curve"].iloc[-1] - 1
    drawdown = result["equity_curve"] / result["equity_curve"].cummax() - 1
    print("Educational synthetic-data backtest (excludes fees and slippage)")
    print(f"Total return: {total_return:.2%}")
    print(f"Maximum drawdown: {drawdown.min():.2%}")


if __name__ == "__main__":
    main()
