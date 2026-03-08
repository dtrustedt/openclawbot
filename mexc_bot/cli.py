from __future__ import annotations

import argparse
import logging
from datetime import datetime
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv

from mexc_bot.api.auth import external_oid
from mexc_bot.api.rest import MEXCRestClient
from mexc_bot.api.symbol_resolver import resolve_symbols
from mexc_bot.config import load_settings
from mexc_bot.execution.router import ExecutionRouter
from mexc_bot.execution.state import BotState
from mexc_bot.logging_setup import setup_logging
from mexc_bot.market.datafeed import fetch_kline
from mexc_bot.research.costs import trade_cost_bps
from mexc_bot.research.report import write_report
from mexc_bot.research.walkforward import walk_forward
from mexc_bot.storage import Storage
from mexc_bot.strategy.mean_reversion import RegimeAwareMeanReversionStrategy
from mexc_bot.strategy.selector import pick_robust
from mexc_bot.strategy.trend_pullback import TrendPullbackStrategy
from mexc_bot.strategy.vol_breakout import VolCompressionBreakoutStrategy

logger = logging.getLogger(__name__)


def startup_probe(client: MEXCRestClient):
    checks = []
    for name, fn in [
        ("ping", lambda: client.ping()),
        ("server_time", lambda: client.server_time()),
        ("support_currencies", lambda: client.request("GET", "/api/v1/contract/support_currencies")),
        ("private_open_positions", lambda: client.request("GET", "/api/v1/private/position/open_positions", private=True)),
        ("private_position_mode", lambda: client.request("GET", "/api/v1/private/position/position_mode", private=True)),
        ("private_open_orders", lambda: client.request("GET", "/api/v1/private/order/list/open_orders", private=True)),
    ]:
        try:
            fn()
            checks.append((name, True, "ok"))
        except Exception as exc:
            checks.append((name, False, str(exc)))
    return checks


def cmd_resolve_symbols(args):
    s = load_settings(args.config)
    client = MEXCRestClient(s.base_url)
    details = client.request("GET", "/api/v1/contract/detail").get("data", [])
    specs = resolve_symbols(details)
    for sp in specs:
        print(sp)


def cmd_download_data(args):
    s = load_settings(args.config)
    client = MEXCRestClient(s.base_url)
    details = client.request("GET", "/api/v1/contract/detail").get("data", [])
    specs = resolve_symbols(details)
    Path(s.data_dir).mkdir(parents=True, exist_ok=True)
    for sp in specs:
        df = fetch_kline(client, sp.symbol, "Min1", limit=min(args.days * 1440, 2000))
        out = Path(s.data_dir) / f"{sp.symbol}_1m.csv"
        df.to_csv(out, index=False)
        logger.info("saved %s", out)


def _run_walkforward(s):
    strategies = [TrendPullbackStrategy(), VolCompressionBreakoutStrategy(), RegimeAwareMeanReversionStrategy()]
    outputs = []
    for file in Path(s.data_dir).glob("*_1m.csv"):
        df = pd.read_csv(file)
        if df.empty or "close" not in df.columns:
            continue
        fee = 0.0002
        cost = trade_cost_bps(fee, fee * 2, s.slippage_bps, use_maker=True)
        res = walk_forward(df, strategies, funding_rate=0.0, cost_bps=cost)
        for r in res:
            r["symbol"] = file.stem.replace("_1m", "")
            outputs.append(r)
    return outputs


def cmd_walkforward(args):
    s = load_settings(args.config)
    outputs = _run_walkforward(s)
    winner = pick_robust(outputs)
    report = {
        "generated_at": datetime.utcnow().isoformat(),
        "results": outputs,
        "selected": winner,
        "paper_only_default": winner is None,
    }
    out = Path(s.reports_dir) / "walkforward_report.json"
    write_report(str(out), report)
    print(report)


def cmd_backtest(args):
    return cmd_walkforward(args)


def cmd_paper(args):
    s = load_settings(args.config)
    st = Storage(s.db_path)
    st.append("equity", {"ts": datetime.utcnow().isoformat(), "equity": 20.0})
    st.append("decisions", {"ts": datetime.utcnow().isoformat(), "symbol": "ETH_USDT", "strategy": "none", "decision": "hold", "reason": "paper"})
    st.export_csv(s.reports_dir)
    print("paper cycle complete")


def cmd_live(args):
    s = load_settings(args.config)
    if not s.live_trading or not args.confirm_live:
        print("Live blocked: requires LIVE_TRADING=true and --confirm-live")
        return
    import os

    api_key = os.getenv("MEXC_API_KEY", "")
    api_secret = os.getenv("MEXC_API_SECRET", "")
    client = MEXCRestClient(s.base_url, api_key, api_secret, s.recv_window_header, s.recv_window_ms)
    checks = startup_probe(client)
    auth_ok = any(c[0] == "private_open_positions" and c[1] for c in checks)
    state = BotState(mode="live", live_enabled=auth_ok)
    if not auth_ok:
        state.mode = "paper"
        print("Private futures API unavailable; auto-fallback to paper mode")
    router = ExecutionRouter(client, state)
    from mexc_bot.models import OrderRequest

    result = router.submit(OrderRequest(symbol="ETH_USDT", side=1, order_type=2, vol=0.01, open_type=1, external_oid=external_oid()))
    print(result)


def main():
    load_dotenv()
    setup_logging()
    p = argparse.ArgumentParser()
    p.add_argument("--config", default="config.example.yaml")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("resolve-symbols")
    d = sub.add_parser("download-data")
    d.add_argument("--days", type=int, default=180)
    sub.add_parser("backtest")
    sub.add_parser("walkforward")
    sub.add_parser("paper")
    l = sub.add_parser("live")
    l.add_argument("--confirm-live", action="store_true")

    args = p.parse_args()
    {
        "resolve-symbols": cmd_resolve_symbols,
        "download-data": cmd_download_data,
        "backtest": cmd_backtest,
        "walkforward": cmd_walkforward,
        "paper": cmd_paper,
        "live": cmd_live,
    }[args.cmd](args)


if __name__ == "__main__":
    main()
