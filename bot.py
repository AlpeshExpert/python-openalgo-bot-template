"""Run the sample strategy in paper mode using synthetic prices only."""

from __future__ import annotations

import logging
import os

import numpy as np
import pandas as pd
from dotenv import load_dotenv

from strategy import generate_signals

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def sample_bars(count: int = 120, seed: int = 7) -> pd.DataFrame:
    """Create repeatable synthetic close prices for a safe local demo."""
    rng = np.random.default_rng(seed)
    returns = rng.normal(loc=0.0003, scale=0.01, size=count)
    close = 100 * np.cumprod(1 + returns)
    return pd.DataFrame({"close": close})


def main() -> None:
    load_dotenv()
    paper_trading = os.getenv("PAPER_TRADING", "true").strip().lower()
    if paper_trading not in {"true", "1", "yes", "on"}:
        raise RuntimeError("This template only supports paper mode; live execution is disabled.")

    signals = generate_signals(sample_bars())
    latest = signals.iloc[-1]
    logger.info(
        "PAPER ONLY | sample close=%.2f | fast SMA=%s | slow SMA=%s | entry=%s | exit=%s",
        latest["close"],
        "%.2f" % latest["fast_sma"] if pd.notna(latest["fast_sma"]) else "warming up",
        "%.2f" % latest["slow_sma"] if pd.notna(latest["slow_sma"]) else "warming up",
        bool(latest["entry_signal"]),
        bool(latest["exit_signal"]),
    )
    logger.info("No broker connection or orders are made by this example.")


if __name__ == "__main__":
    main()
