"""
System Contract & Invariant Enforcement Guards.
Shared across ConfluenceEngine, PaperTrader, CapitalAdvisor, PostMortemManager, and Desk CLIs
to guarantee zero cross-module drift and strict schema-clamped Council self-tuning.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple


CANONICAL_DATA_SOURCES = ("live_ws", "sqlite_cache", "synthetic")


def is_breakeven_result(net_pnl: Any = 0.0, rr_realized: Any = 0.0) -> bool:
    """
    Canonical break-even closure predicate: any closed trade settling within
    <= 0.05R magnitude OR <= $0.02 USD magnitude is classified as CLOSED_BE.
    """
    try:
        r_val = abs(float(rr_realized or 0.0))
        pnl_val = abs(float(net_pnl or 0.0))
        return (r_val <= 0.05) or (pnl_val <= 0.02)
    except (TypeError, ValueError):
        return False

# Soft strategy parameters permitted for autonomous Gemini Council tuning
SOFT_PARAM_BOUNDS: Dict[str, Tuple[float, float]] = {
    "min_sweep_confirmation_candles": (2, 4),   # integer
    "min_rr_ratio": (2.0, 3.5),
    "entry_zone_m15_atr_width": (0.25, 1.00),
    "knn_min_win_rate": (0.40, 0.65),
    "revenge_cooldown_hours": (1.0, 12.0),
    "atr_sl_buffer_multiplier": (0.50, 1.50),
}

# Contract constants permanently locked against any Council / AI mutation
IMMUTABLE_CONTRACT_FIELDS = frozenset({
    "hard_equity_floor",
    "sandbox_starting_capital",
    "max_drawdown_dollars",
    "live_ready_risk_percent",
    "live_hard_cap_risk_percent",
    "jump_slippage_multiplier",
    "require_macro_bias_alignment",
    "block_synthetic_candles",
    "max_concurrent_positions",
    "max_concurrent_positions_small_account",
    "max_per_bucket",
    "max_total_risk_dollars",
    "max_total_risk_percent",
})


def clamp_soft_param(key: str, value: Any) -> Any:
    """Clamps a permitted soft parameter to its contract bounds."""
    if key not in SOFT_PARAM_BOUNDS:
        raise KeyError(f"Parameter '{key}' is not a permitted soft tuning key")
    lo, hi = SOFT_PARAM_BOUNDS[key]
    num = float(value)
    clamped = max(float(lo), min(float(hi), num))
    if key == "min_sweep_confirmation_candles":
        return int(round(clamped))
    return round(clamped, 3)


def validate_and_clamp_tuning_payload(
    filters_data: Dict[str, Any],
    requested_updates: Dict[str, Any],
    trade_id: str = "",
    symbol: str = "GLOBAL",
    target_symbol_override: bool = False,
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    """
    Applies Council soft-parameter updates through strict schema + range clamping.
    - Permitted soft keys are clamped into SOFT_PARAM_BOUNDS and recorded with before/after diff.
    - Immutable contract keys are rejected and logged with status='REJECTED_IMMUTABLE'.
    - Unknown keys are ignored and logged with status='REJECTED_OUT_OF_SCHEMA'.
    """
    now_iso = datetime.now(timezone.utc).isoformat()
    audit_log = filters_data.setdefault("council_mutation_audit", [])
    records: List[Dict[str, Any]] = []

    if target_symbol_override and symbol and symbol != "GLOBAL":
        target_dict = filters_data.setdefault("symbol_overrides", {}).setdefault(symbol, {})
    else:
        target_dict = filters_data

    for key, req_val in (requested_updates or {}).items():
        if key in IMMUTABLE_CONTRACT_FIELDS:
            rec = {
                "timestamp": now_iso,
                "trade_id": str(trade_id),
                "symbol": symbol,
                "parameter": key,
                "requested": req_val,
                "status": "REJECTED_IMMUTABLE",
                "clamped": False,
            }
            records.append(rec)
            audit_log.insert(0, rec)
            continue

        if key not in SOFT_PARAM_BOUNDS:
            rec = {
                "timestamp": now_iso,
                "trade_id": str(trade_id),
                "symbol": symbol,
                "parameter": key,
                "requested": req_val,
                "status": "REJECTED_OUT_OF_SCHEMA",
                "clamped": False,
            }
            records.append(rec)
            audit_log.insert(0, rec)
            continue

        before_val = target_dict.get(key, filters_data.get(key))
        try:
            after_val = clamp_soft_param(key, req_val)
        except (TypeError, ValueError):
            rec = {
                "timestamp": now_iso,
                "trade_id": str(trade_id),
                "symbol": symbol,
                "parameter": key,
                "requested": req_val,
                "status": "REJECTED_INVALID_TYPE",
                "clamped": False,
            }
            records.append(rec)
            audit_log.insert(0, rec)
            continue

        was_clamped = False
        try:
            was_clamped = float(after_val) != float(req_val)
        except (TypeError, ValueError):
            was_clamped = True

        target_dict[key] = after_val
        rec = {
            "timestamp": now_iso,
            "trade_id": str(trade_id),
            "symbol": symbol,
            "scope": f"symbol_overrides.{symbol}" if target_dict is not filters_data else "global",
            "parameter": key,
            "before": before_val,
            "requested": req_val,
            "after": after_val,
            "clamped": was_clamped,
            "status": "APPLIED",
        }
        records.append(rec)
        audit_log.insert(0, rec)

    filters_data["council_mutation_audit"] = audit_log[:50]
    return filters_data, records


def check_macro_invalidation_violation(
    direction: str,
    entry_min: float,
    entry_max: float,
    sl_price: float,
    macro_entry: Optional[Dict[str, Any]],
    current_price: Optional[float] = None,
    require_direction_match: bool = True,
) -> Optional[str]:
    """
    Validates whether an order or setup violates the authoritative H4 macro state:
    - If `require_direction_match`: rejects when H4 bias is opposite or NEUTRAL.
    - If `BEARISH`: invalid when `key_invalidation_level <= entry_max` or `<= sl_price` (or `current_price >= invalidation`).
    - If `BULLISH`: invalid when `key_invalidation_level >= entry_min` or `>= sl_price` (or `current_price <= invalidation`).
    Returns a human-readable violation string, or None when valid.
    """
    if not macro_entry or not isinstance(macro_entry, dict):
        return None

    dir_u = str(direction or "").upper()
    if dir_u not in ("BULLISH", "BEARISH"):
        return None

    m_bias = str(macro_entry.get("macro_bias", "NEUTRAL")).upper()
    if require_direction_match and m_bias in ("BULLISH", "BEARISH", "NEUTRAL") and m_bias != dir_u:
        return f"MACRO_INVALIDATED: Order bias {dir_u} conflicts with authoritative H4 macro_bias={m_bias}"

    inval = macro_entry.get("key_invalidation_level")
    if inval is None:
        return None
    try:
        inval_f = float(inval)
        e_min = float(min(entry_min, entry_max))
        e_max = float(max(entry_min, entry_max))
        sl_f = float(sl_price)
    except (TypeError, ValueError):
        return None

    if dir_u == "BEARISH":
        if inval_f <= e_max:
            return (
                f"MACRO_INVALIDATED: BEARISH entry zone [{e_min:.2f}-{e_max:.2f}] "
                f"reaches/exceeds H4 invalidation {inval_f:.2f}"
            )
        if inval_f <= sl_f:
            return (
                f"MACRO_INVALIDATED: BEARISH SL {sl_f:.2f} sits beyond H4 invalidation {inval_f:.2f}"
            )
        if current_price is not None and float(current_price) >= inval_f:
            return (
                f"MACRO_INVALIDATED: Spot {float(current_price):.2f} broke above BEARISH invalidation {inval_f:.2f}"
            )
    else:  # BULLISH
        if inval_f >= e_min:
            return (
                f"MACRO_INVALIDATED: BULLISH entry zone [{e_min:.2f}-{e_max:.2f}] "
                f"reaches/falls below H4 invalidation {inval_f:.2f}"
            )
        if inval_f >= sl_f:
            return (
                f"MACRO_INVALIDATED: BULLISH SL {sl_f:.2f} sits beyond H4 invalidation {inval_f:.2f}"
            )
        if current_price is not None and float(current_price) <= inval_f:
            return (
                f"MACRO_INVALIDATED: Spot {float(current_price):.2f} broke below BULLISH invalidation {inval_f:.2f}"
            )

    return None


def resolve_df_data_source(
    ws: Any = None,
    df: Any = None,
    symbol: str = "",
    timeframe: str = "",
) -> str:
    """
    Determines canonical data provenance ('live_ws' | 'sqlite_cache' | 'synthetic')
    across DataFrame metadata and WSInterceptor state, safely handling unit-test MagicMocks.
    """
    if df is not None and hasattr(df, "attrs"):
        ds = df.attrs.get("data_source")
        if isinstance(ds, str) and ds in CANONICAL_DATA_SOURCES:
            return ds

    if ws is not None:
        getter = getattr(ws, "get_data_source", None)
        if callable(getter):
            try:
                ds = getter(symbol, timeframe)
                if isinstance(ds, str) and ds in CANONICAL_DATA_SOURCES:
                    return ds
            except Exception:
                pass

        last_ds = getattr(ws, "last_data_source", None)
        if isinstance(last_ds, str) and last_ds in CANONICAL_DATA_SOURCES:
            return last_ds

        last_src = getattr(ws, "last_source", None)
        if isinstance(last_src, str):
            if last_src == "SYNTHETIC_FALLBACK":
                return "synthetic"
            if last_src == "SQLITE_CACHE_FALLBACK":
                return "sqlite_cache"
            if last_src.startswith("wss://"):
                return "live_ws"

    return "live_ws" if df is not None else "synthetic"
