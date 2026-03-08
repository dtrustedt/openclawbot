from __future__ import annotations
import logging
from mexc_bot.models import ContractSpec

logger = logging.getLogger(__name__)


def parse_contract(item: dict) -> ContractSpec:
    return ContractSpec(
        symbol=item["symbol"],
        price_unit=float(item["priceUnit"]),
        vol_unit=float(item["volUnit"]),
        contract_size=float(item["contractSize"]),
        min_vol=float(item["minVol"]),
        maker_fee_rate=float(item.get("makerFeeRate", 0.0)),
        taker_fee_rate=float(item.get("takerFeeRate", 0.0)),
        initial_margin_rate=float(item.get("initialMarginRate", 0.01)),
        maintenance_margin_rate=float(item.get("maintenanceMarginRate", 0.005)),
        position_open_type=int(item.get("positionOpenType", 1)),
        state=int(item.get("state", 1)),
        api_allowed=bool(item.get("apiAllowed", False)),
    )


def resolve_symbols(contracts: list[dict]) -> list[ContractSpec]:
    wanted = {"ETH_USDT", "XRP_USDT"}
    by_symbol = {x["symbol"]: x for x in contracts}
    third = None
    if "XUI_USDT" in by_symbol and by_symbol["XUI_USDT"].get("state") == 0 and by_symbol["XUI_USDT"].get("apiAllowed"):
        third = "XUI_USDT"
    elif "SUI_USDT" in by_symbol and by_symbol["SUI_USDT"].get("state") == 0 and by_symbol["SUI_USDT"].get("apiAllowed"):
        third = "SUI_USDT"
        logger.warning("Substitution: XUI_USDT unavailable, using SUI_USDT")
    if third:
        wanted.add(third)
    specs = []
    for sym in wanted:
        it = by_symbol.get(sym)
        if not it:
            continue
        if int(it.get("state", 1)) == 0 and bool(it.get("apiAllowed", False)):
            specs.append(parse_contract(it))
    return specs
