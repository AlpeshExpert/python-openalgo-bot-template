# Python OpenAlgo Bot Template

A clone-and-customize Python scaffold for OpenAlgo trading bots. It includes a sample moving-average strategy, reusable indicators, a basic backtest, and a paper-only bot runner. No live orders are submitted by this template.

## Project layout

```text
.
├── .env.example        # Copy to .env; never commit credentials
├── bot.py
├── strategy.py
├── indicators.py
├── backtest.py
├── requirements.txt
└── .agents/
    └── skills/         # Install the OpenAlgo indicator skills here
```

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1

pip install -r requirements.txt
cp .env.example .env  # Windows: Copy-Item .env.example .env
python backtest.py
python bot.py
```

The bot runner is paper-only: it generates example prices and prints signals. It does not connect to a broker or place orders. Treat backtest results as educational; they do not predict future performance.

## Configure OpenAlgo indicator skills

Install the upstream skills with the skills CLI from the repository root:

```bash
npx skills add marketcalls/openalgo-indicator-skills
```

The CLI detects supported agents and installs the skills in their expected directories, including `.agents/skills/` for agents such as GitHub Copilot and Cursor. See [`.agents/skills/README.md`](.agents/skills/README.md) for details.

## Customize

- `indicators.py`: add reusable indicator calculations.
- `strategy.py`: define entry/exit signal rules.
- `backtest.py`: evaluate a strategy against historical OHLCV data. Signals are shifted before returns are calculated to avoid using same-bar information.
- `bot.py`: connect your own data source and execution adapter. Keep paper trading enabled until you have independently validated your implementation and risk controls.

`.env` is intentionally ignored by Git. Copy `.env.example` and keep any real API key local. This scaffold does not currently initialize an OpenAlgo client or execute trades.
