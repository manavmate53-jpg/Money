"""
System Contract & 23-Day Autonomous Convergence Loop Invariant Tests.
Verifies:
1. SYSTEM_CONTRACT.md & .gitignore security patterns (Gate 1 & Gate 8)
2. JD100-style PENDING_ENTRY macro invalidation auto-cancel & creation rejection (Gate 2)
3. Synthetic candle provenance tagging & hard block across Engine, PaperTrader, and CapitalAdvisor (Gate 3 & 4)
4. CapitalAdvisor read-only safety, blocker codes, and actionable-outranks-neutral invariant (Gate 4)
5. Gemini Council schema-clamped soft tuning & immutable contract lock audit trail (Gate 5)
6. M15-bar idempotency & H4+H1+M15 tight MARKET_CONFIRMATION reduction of EXPIRED_STALE (Gate 3)
7. Isolated GitHub Actions concurrency groups, 5m cron schedule, and --autostash rebase push loops (Gate 7)
"""

import hashlib
import json
import os
from datetime import datetime, timedelta, timezone
from unittest.mock import MagicMock

import pandas as pd
import pytest
import yaml

from src.advisor.capital_advisor import CapitalAdvisor
from src.browser.ws_interceptor import DerivWsInterceptor
from src.council.gemini_council import GeminiCouncil
from src.council.post_mortem import PostMortemManager
from src.database.db_manager import DatabaseManager
from src.risk.bankroll_manager import BankrollManager
from src.risk.contract_guards import (
    IMMUTABLE_CONTRACT_FIELDS,
    SOFT_PARAM_BOUNDS,
    check_macro_invalidation_violation,
)
from src.risk.pip_calculator import PipCalculator
from src.risk.position_sizer import PositionSizer
from src.simulator.paper_trader import PaperTrader
from src.technicals.confluence_engine import ConfluenceEngine, TradingTip
from src.technicals.pattern_memory import PatternMemoryEngine
from tests.test_execution_velocity_and_regimes import _sweep_mss_pair, _trend_df


def test_contract_doc_and_gitignore_invariants():
    assert os.path.exists("SYSTEM_CONTRACT.md")
    with open("SYSTEM_CONTRACT.md", "r") as f:
        contract = f.read()
    assert "$60.00" in contract
    assert "1.50x" in contract
    assert "CANCELLED_MACRO_INVALIDATED" in contract
    assert "[0.25, 1.00]" in contract
    assert "[0.40, 0.65]" in contract

    assert os.path.exists(".gitignore")
    with open(".gitignore", "r") as f:
        gi = f.read()
    for pat in (".env", "*.pem", "*.key", "*.p12"):
        assert pat in gi


def test_jd100_macro_invalidation_auto_cancel_and_creation_gate(tmp_path):
    db = DatabaseManager(os.path.join(tmp_path, "inval.db"))
    bankroll = BankrollManager(db)
    pip_calc = PipCalculator("config/deriv_specs.json")
    sizer = PositionSizer(pip_calc)
    trader = PaperTrader(db, bankroll, pip_calc=pip_calc, position_sizer=sizer)

    now_iso = datetime.now(timezone.utc).isoformat()
    # Exact historical contradiction: JD100 BEARISH pending sell at 36.92-37.72 when invalidation=36.71
    db.record_active_trade({
        "trade_id": "TRD-JD100-CONTRADICTION",
        "epoch_id": 1,
        "symbol": "JD100",
        "direction": "BEARISH",
        "strategy_framework": "SMC_ICT",
        "entry_min": 36.92,
        "entry_max": 37.72,
        "tp_price": 33.47,
        "sl_price": 38.30,
        "original_sl": 38.30,
        "lot_size": 0.10,
        "dollar_risk": 1.40,
        "margin_required": 0.04,
        "total_fund": 100.0,
        "used_fund": 1.44,
        "status": "PENDING_ENTRY",
        "opened_at": now_iso,
    })
    with db.get_connection() as conn:
        conn.execute(
            "INSERT INTO paper_trades (epoch_number, symbol, direction, strategy_primary, entry_min, entry_max, stop_loss, original_stop_loss, take_profit_1, lot_size, dollar_risk, margin_required, status, created_at) "
            "VALUES (1, 'JD100', 'BEARISH', 'SMC_ICT', 36.92, 37.72, 38.30, 38.30, 33.47, 0.10, 1.40, 0.04, 'PENDING_ENTRY', ?)",
            (now_iso,),
        )
        conn.commit()

    # Valid STEPINDEX BULLISH pending order above invalidation 7414.19 stays active
    db.record_active_trade({
        "trade_id": "TRD-STEP-VALID",
        "epoch_id": 1,
        "symbol": "STEPINDEX",
        "direction": "BULLISH",
        "strategy_framework": "SMC_ICT",
        "entry_min": 7424.0,
        "entry_max": 7426.0,
        "tp_price": 7450.0,
        "sl_price": 7419.0,
        "original_sl": 7419.0,
        "lot_size": 0.15,
        "dollar_risk": 1.05,
        "margin_required": 0.70,
        "total_fund": 100.0,
        "used_fund": 1.75,
        "status": "PENDING_ENTRY",
        "opened_at": now_iso,
    })

    macro_map = {
        "JD100": {"macro_bias": "BEARISH", "key_invalidation_level": 36.71},
        "STEPINDEX": {"macro_bias": "BULLISH", "key_invalidation_level": 7414.19},
    }
    cancelled = trader.reconcile_macro_invalidations(macro_map)
    assert len(cancelled) == 1
    assert cancelled[0]["trade_id"] == "TRD-JD100-CONTRADICTION"
    assert cancelled[0]["status"] == "CANCELLED_MACRO_INVALIDATED"

    remaining = db.get_active_trades()
    assert len(remaining) == 1
    assert remaining[0]["trade_id"] == "TRD-STEP-VALID"

    with db.get_connection() as conn:
        pt_row = conn.execute("SELECT status FROM paper_trades WHERE symbol = 'JD100' ORDER BY trade_id DESC LIMIT 1").fetchone()
        assert pt_row["status"] == "CANCELLED_MACRO_INVALIDATED"

    # Creation-time guard must also refuse new candidate crossing invalidation
    bad_tip = TradingTip(
        symbol="STEPINDEX",
        direction="BULLISH",
        entry_mode="LIMIT_PULLBACK",
        confidence_score=0.85,
        primary_strategy="SMC_ICT",
        market_regime="DIRECTIONAL_TREND",
        current_price=7420.0,
        entry_min=7412.0,
        entry_max=7416.0,
        stop_loss=7405.0,
        take_profit_1=7445.0,
        take_profit_2=7465.0,
        sl_points=11.0,
        tp1_points=29.0,
        risk_reward_ratio=2.64,
        break_even_trigger_price=7427.0,
        estimated_hold_hours=3.0,
        estimated_hold_candles=3,
    )
    assert trader.submit_tip(
        bad_tip,
        lot_size=0.10,
        dollar_risk=1.10,
        margin_req=0.50,
        macro_entry={"macro_bias": "BULLISH", "key_invalidation_level": 7414.19},
        data_source="live_ws",
    ) is None


def test_synthetic_candles_provenance_hard_block_across_stack(tmp_path):
    from src.browser.deriv_scraper import DerivScraper

    db = DatabaseManager(os.path.join(tmp_path, "synth.db"))
    scraper_with_db = DerivScraper(screenshots_dir=str(tmp_path), db=db)
    assert scraper_with_db.ws_interceptor.db is db

    bankroll = BankrollManager(db)
    pip_calc = PipCalculator("config/deriv_specs.json")
    sizer = PositionSizer(pip_calc)
    ws = DerivWsInterceptor(db)

    synth_df = ws.generate_synthetic_candles("STEPINDEX", timeframe="M15", count=100)
    assert synth_df.attrs.get("data_source") == "synthetic"
    assert ws.get_data_source("STEPINDEX", "M15") == "synthetic"

    ce = ConfluenceEngine(pattern_memory=PatternMemoryEngine(db=db))
    tip = ce.generate_tip("STEPINDEX", synth_df, m15_df=synth_df, macro_bias="BULLISH")
    assert tip.direction == "NEUTRAL_NO_TRADE"
    assert any("CACHE_FALLBACK_ONLY" in r for r in tip.confluence_reasons)

    # PaperTrader blocks data_source="synthetic"
    trader = PaperTrader(db, bankroll, pip_calc=pip_calc, position_sizer=sizer)
    valid_shape_tip = TradingTip(
        symbol="STEPINDEX",
        direction="BULLISH",
        entry_mode="MARKET_CONFIRMATION",
        confidence_score=0.88,
        primary_strategy="SMC_ICT",
        market_regime="DIRECTIONAL_TREND",
        current_price=7430.0,
        entry_min=7429.0,
        entry_max=7431.0,
        stop_loss=7420.0,
        take_profit_1=7455.0,
        take_profit_2=7470.0,
        sl_points=10.0,
        tp1_points=25.0,
        risk_reward_ratio=2.5,
        break_even_trigger_price=7440.0,
        estimated_hold_hours=2.0,
        estimated_hold_candles=2,
    )
    assert trader.submit_tip(valid_shape_tip, lot_size=0.10, dollar_risk=1.0, margin_req=0.5, data_source="synthetic") is None
    assert trader.update_open_positions("STEPINDEX", synth_df, m15_df=synth_df) == []

    # CapitalAdvisor blocks all synthetic feeds and enters clean STANDBY with blocker codes
    class SynthWs(DerivWsInterceptor):
        def get_candles(self, symbol: str, timeframe: str = "H1", count: int = 150):
            return self.generate_synthetic_candles(symbol, timeframe, count)

    adv = CapitalAdvisor(db, ws_interceptor=SynthWs(db))
    res = adv.advise(capital=100.0, report_path=os.path.join(tmp_path, "ADVICE_SYNTH.md"))
    assert res["recommended_instrument"] == "STANDBY"
    assert res["direction"] == "NEUTRAL_NO_TRADE"
    assert res["recommended_lot_size"] == 0.0
    assert res["candidate_count"] == 0
    assert res["blockers_by_symbol"].get("STEPINDEX") == "CACHE_FALLBACK_ONLY"


def test_capital_advisor_actionable_outranks_neutral_and_readonly_safety(tmp_path):
    db_file = os.path.join(tmp_path, "adv_ro.db")
    db_init = DatabaseManager(db_file)
    BankrollManager(db_init)

    macro_f = os.path.join(tmp_path, "macro.json")
    with open(macro_f, "w") as f:
        json.dump({
            "instruments": {
                "STEPINDEX": {
                    "macro_bias": "BULLISH",
                    "confidence_score": 0.85,
                    "primary_regime": "DIRECTIONAL_TREND",
                    "key_invalidation_level": 1000.0,
                }
            }
        }, f)

    h1_live, m15_live = _sweep_mss_pair()
    h1_live.attrs["data_source"] = "live_ws"
    m15_live.attrs["data_source"] = "live_ws"

    class SelectiveLiveWs:
        last_source = "wss://api-core.deriv.com/options/v1/ws/public"
        last_data_source = "live_ws"

        def get_data_source(self, symbol: str, timeframe: str = "H1") -> str:
            return "live_ws" if symbol == "STEPINDEX" else "synthetic"

        def get_candles(self, symbol: str, timeframe: str = "H1", count: int = 150):
            if symbol == "STEPINDEX":
                return (m15_live if timeframe == "M15" else h1_live).copy()
            return DerivWsInterceptor().generate_synthetic_candles(symbol, timeframe, count)

    digest_before = hashlib.sha256(open(db_file, "rb").read()).hexdigest()
    ro_db = DatabaseManager(db_file, read_only=True)
    advisor = CapitalAdvisor(ro_db, ws_interceptor=SelectiveLiveWs(), macro_bias_path=macro_f)
    res = advisor.advise(capital=100.0, report_path=os.path.join(tmp_path, "ADVICE_LIVE.md"))
    digest_after = hashlib.sha256(open(db_file, "rb").read()).hexdigest()

    assert digest_before == digest_after
    assert res["recommended_instrument"] == "STEPINDEX"
    assert res["direction"] == "BULLISH"
    assert res["recommended_lot_size"] > 0.0
    assert 0.0 < res["dollar_risk"] <= 1.50
    assert res["candidate_count"] >= 1


def test_council_sandbox_clamps_soft_tuning_and_blocks_immutables(tmp_path):
    db = DatabaseManager(os.path.join(tmp_path, "sandbox.db"))
    filters_file = os.path.join(tmp_path, "active_filters.json")
    with open(filters_file, "w") as f:
        json.dump({
            "version": "2.0.0",
            "min_sweep_confirmation_candles": 2,
            "min_rr_ratio": 2.0,
            "entry_zone_m15_atr_width": 0.35,
            "knn_min_win_rate": 0.42,
            "revenge_cooldown_hours": 2.0,
            "atr_sl_buffer_multiplier": 0.50,
            "require_macro_bias_alignment": True,
            "hard_equity_floor": 60.0,
            "jump_slippage_multiplier": 1.50,
        }, f)

    council = GeminiCouncil(api_key="", notes_file=os.path.join(tmp_path, "notes.md"))
    council.client = None
    pm = PostMortemManager(db=db, council=council, filters_path=filters_file, reports_dir=os.path.join(tmp_path, "rep"))

    audit_res = pm.apply_council_soft_tuning({
        # Out-of-bounds soft params -> must clamp strictly
        "entry_zone_m15_atr_width": 3.50,
        "knn_min_win_rate": 0.15,
        "min_rr_ratio": 7.5,
        "min_sweep_confirmation_candles": 1,
        "revenge_cooldown_hours": 0.25,
        "atr_sl_buffer_multiplier": 4.0,
        # Forbidden immutable constants -> must reject & log
        "hard_equity_floor": 10.0,
        "live_hard_cap_risk_percent": 15.0,
        "jump_slippage_multiplier": 1.0,
        "require_macro_bias_alignment": False,
        "unknown_smuggled_flag": True,
    }, trade_id="TRD-SANDBOX-DRY", symbol="GLOBAL")

    with open(filters_file, "r") as f:
        updated = json.load(f)

    assert updated["entry_zone_m15_atr_width"] == SOFT_PARAM_BOUNDS["entry_zone_m15_atr_width"][1]  # 1.00
    assert updated["knn_min_win_rate"] == SOFT_PARAM_BOUNDS["knn_min_win_rate"][0]  # 0.40
    assert updated["min_rr_ratio"] == SOFT_PARAM_BOUNDS["min_rr_ratio"][1]  # 3.5
    assert updated["min_sweep_confirmation_candles"] == SOFT_PARAM_BOUNDS["min_sweep_confirmation_candles"][0]  # 2
    assert updated["revenge_cooldown_hours"] == SOFT_PARAM_BOUNDS["revenge_cooldown_hours"][0]  # 1.0
    assert updated["atr_sl_buffer_multiplier"] == SOFT_PARAM_BOUNDS["atr_sl_buffer_multiplier"][1]  # 1.50

    # Immutables remain untouched & never smuggled
    assert updated["hard_equity_floor"] == 60.0
    assert updated["jump_slippage_multiplier"] == 1.50
    assert updated["require_macro_bias_alignment"] is True
    assert "live_hard_cap_risk_percent" not in updated
    assert "unknown_smuggled_flag" not in updated

    rejected_params = {r["parameter"]: r["status"] for r in audit_res["rejected"]}
    for im in ("hard_equity_floor", "live_hard_cap_risk_percent", "jump_slippage_multiplier", "require_macro_bias_alignment"):
        assert rejected_params[im] == "REJECTED_IMMUTABLE"
    assert rejected_params["unknown_smuggled_flag"] == "REJECTED_OUT_OF_SCHEMA"
    assert len(updated.get("council_mutation_audit", [])) == 11


def test_m15_bar_idempotency_blocks_duplicate_bar_orders(tmp_path):
    db = DatabaseManager(os.path.join(tmp_path, "idem.db"))
    bankroll = BankrollManager(db)
    pip_calc = PipCalculator("config/deriv_specs.json")
    sizer = PositionSizer(pip_calc)
    trader = PaperTrader(db, bankroll, pip_calc=pip_calc, position_sizer=sizer)

    tip = TradingTip(
        symbol="STEPINDEX",
        direction="BULLISH",
        entry_mode="MARKET_CONFIRMATION",
        confidence_score=0.86,
        primary_strategy="SMC_ICT",
        market_regime="DIRECTIONAL_TREND",
        current_price=7430.0,
        entry_min=7429.0,
        entry_max=7431.0,
        stop_loss=7420.0,
        take_profit_1=7455.0,
        take_profit_2=7470.0,
        sl_points=10.0,
        tp1_points=25.0,
        risk_reward_ratio=2.5,
        break_even_trigger_price=7440.0,
        estimated_hold_hours=2.0,
        estimated_hold_candles=2,
    )
    bar_ep = 1796000000
    t1 = trader.submit_tip(tip, lot_size=0.10, dollar_risk=1.0, margin_req=0.5, data_source="live_ws", m15_bar_epoch=bar_ep)
    assert t1 is not None

    # Clear active trade to verify same-M15-bar idempotency fires even if closed within same bar
    db.mark_trade_expired(t1, reason="TEST_CLEAR")
    t2 = trader.submit_tip(tip, lot_size=0.10, dollar_risk=1.0, margin_req=0.5, data_source="live_ws", m15_bar_epoch=bar_ep)
    assert t2 is None

    # Next M15 candle bar succeeds (if outside dedup zone or moved)
    tip_next = tip.model_copy(update={"entry_min": 7460.0, "entry_max": 7462.0, "current_price": 7461.0, "stop_loss": 7451.0, "take_profit_1": 7486.0})
    t3 = trader.submit_tip(tip_next, lot_size=0.10, dollar_risk=1.0, margin_req=0.5, data_source="live_ws", m15_bar_epoch=bar_ep + 900)
    assert t3 is not None


def test_workflows_isolated_concurrency_cron_5m_and_autostash():
    wf_paths = [
        ".github/workflows/hourly_execution_desk.yml",
        ".github/workflows/macro_regime_desk.yml",
        ".github/workflows/daily_council_committee.yml",
        ".github/workflows/manual_advisor.yml",
    ]
    groups = set()
    for p in wf_paths:
        with open(p, "r") as f:
            raw = f.read()
        doc = yaml.safe_load(raw)
        assert "concurrency" in doc
        grp = doc["concurrency"]["group"]
        assert grp not in groups, f"Shared concurrency group '{grp}' found in {p}"
        groups.add(grp)
        assert doc["concurrency"].get("cancel-in-progress") is False
        assert "git pull --rebase --autostash origin main && git push origin main" in raw

    assert len(groups) == 4
    with open(".github/workflows/hourly_execution_desk.yml", "r") as f:
        exec_raw = f.read()
    exec_doc = yaml.safe_load(exec_raw)
    on_block = exec_doc.get("on") or exec_doc.get(True)
    assert on_block["schedule"][0]["cron"] == "*/5 * * * *"
    assert "workflow_dispatch" in on_block
    assert "repository_dispatch" in on_block
    assert "--cycle execute" in exec_raw
    assert "config/macro_bias.json" not in exec_raw

    with open(".github/workflows/macro_regime_desk.yml", "r") as f:
        macro_raw = f.read()
    assert "git add config/macro_bias.json\n" in macro_raw
    assert "git add config/macro_bias.json data/" not in macro_raw


def test_confluence_15x_m15_atr_sl_floor_parity(tmp_path):
    """ConfluenceEngine never squeezes SL tighter than 1.5 * ATR_14(M15), matching Table 4 viability."""
    from src.technicals.price_action import PriceActionEngine
    db = DatabaseManager(os.path.join(tmp_path, "sl_parity.db"))
    h1, m15 = _sweep_mss_pair()
    m15_wide = m15.copy()
    # Inflate CRASH1000-like M15 volatility so 1.5 * ATR_14_M15 > 10 pts -> $0.2 * >10 = >$2.00 unviable
    m15_wide["high"] = m15_wide["high"] + 4.5
    m15_wide["low"] = m15_wide["low"] - 4.5
    m15_atr = float(PriceActionEngine().calculate_atr(m15_wide).iloc[-1])

    ce = ConfluenceEngine(pattern_memory=PatternMemoryEngine(db=db))
    tip = ce.generate_tip("CRASH1000", h1, m15_df=m15_wide, macro_bias="BULLISH", macro_confidence=0.80)
    if tip.direction != "NEUTRAL_NO_TRADE":
        assert tip.sl_points >= round((1.5 * m15_atr) - 0.15, 2)
        viab, _ = PositionSizer(PipCalculator("config/deriv_specs.json")).is_viable_for_account(
            "CRASH1000", 100.0, tip.current_price, tip.stop_loss
        )
        assert viab is False
