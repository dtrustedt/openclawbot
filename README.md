# MEXC Research-First Perps Bot (Python 3.11)

A complete repository for **backtest + walk-forward + paper trading first**, with guarded live routing for MEXC USDT-margined perpetual futures.

## Reality check

- No bot can honestly guarantee profitability.
- A ~20 USDT futures account is extremely fragile.
- Fees, slippage, min order size, and liquidation risk can make symbols untradeable.
- MEXC futures private API permissions may block live trading on ordinary accounts.
- There is no sandbox, so run paper mode first.

If no robust positive expectancy survives realistic costs in walk-forward tests, this project remains **paper-only by default**.

## Exchange facts encoded

- REST base URL: `https://api.mexc.com`
- Public WS endpoint: `wss://contract.mexc.com/edge`
- Private headers: `ApiKey`, `Request-Time`, `Signature`, and configurable receive-window header (default `Recv-Window`)
- Signature: `HMAC_SHA256(accessKey + timestamp + parameterString)`
- GET/DELETE parameter string: sorted query parameters
- POST parameter string: raw compact JSON
- Contract metadata loaded dynamically from `/api/v1/contract/detail`

## Modes

- `backtest`
- `paper`
- `live` (disabled unless config `live_trading=true` AND CLI `--confirm-live`)

Live failures (maintenance/permission/auth) automatically degrade to paper mode.

## Strategy families

Implemented and evaluated via walk-forward:

1. Higher-timeframe trend + pullback entry
2. Volatility compression breakout
3. Regime-aware mean reversion

Selection rule chooses simplest robust OOS strategy after costs. If none survive, the report flags paper-only default.

## Safety defaults

- Isolated margin preferred (`openType=1`) when supported.
- At most one open position across symbols by default.
- Conservative leverage cap (default 3x).
- Hard stops + local watchdog flatten behavior.
- Daily max loss, consecutive loss cooldown, and drawdown kill-switch.
- No martingale, no averaging down.

## CLI

```bash
python -m mexc_bot.cli resolve-symbols
python -m mexc_bot.cli download-data --days 180
python -m mexc_bot.cli backtest
python -m mexc_bot.cli walkforward
python -m mexc_bot.cli paper
python -m mexc_bot.cli live --confirm-live
```

## Quickstart

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
cp .env.example .env
cp config.example.yaml config.yaml
pytest -q
python -m mexc_bot.cli --config config.yaml resolve-symbols
python -m mexc_bot.cli --config config.yaml download-data --days 180
python -m mexc_bot.cli --config config.yaml backtest
python -m mexc_bot.cli --config config.yaml paper
# only after paper and credentials/permissions are verified:
python -m mexc_bot.cli --config config.yaml live --confirm-live
```

## Notes on endpoint availability

Some private futures order/position-management endpoints are frequently in maintenance. The bot probes capabilities at startup and fails safe:

- live routing only if explicit and private auth probe succeeds
- order submit failures switch mode to paper without crashing
- private WS is optional; REST reconciliation is primary
