# SYSTEM CONTRACT — Autonomous Deriv Bot Architecture & State Invariants

**Repository**: `manavmate53-jpg/Money` (`main`)  
**Capital Epoch**: `#1` (`$100.00` sandbox base / `$60.00` hard drawdown floor)  
**Horizon**: 30-Day Calibration Window (Unattended autonomous execution via 5-minute cron)  

---

## 1. Single-Writer State Ownership

Every persistent file and database table has **one authoritative writer**. Concurrent desks never race to mutate shared strategy files or trade ledgers:

| Artifact / Table | Sole Authoritative Writer | Read-Only Consumers | Mutation Cadence |
| :--- | :--- | :--- | :--- |
| `config/macro_bias.json` | **Desk 2 (`--cycle macro`)** via `macro_regime_desk.yml` | Desk 1, Desk 3, Desk 4, Status | Every 4 hours (H4 close cron) |
| `data/trading_state.db` (`active_trades`, `paper_trades`, `candles`, `system_kv` M15/eval keys) | **Desk 1 (`--cycle execute` / `hourly`)** via `PaperTrader` | Desk 4, Status Reporter (`read_only=True`) | Every 5 minutes (`*/5 * * * *`) |
| `data/trading_state.db` (`profitable_trades`, `losing_trades`, `vault_ledger`, `council_journal`, `simulation_epochs`) | **Desk 1 & Desk 3 (`--cycle council`)** via `BankrollManager` & `PostMortemManager` | Desk 4, Status Reporter (`read_only=True`) | On trade close + Daily Council cron |
| `config/active_filters.json` & `config/strategy_weights.json` | **Desk 3 (`PostMortemManager`)** (closed-trade post-mortem only) | Desk 1 (`ConfluenceEngine`), Desk 4 | Only after resolved trade audit |
| `reports/LATEST_ADVICE.md` | **Desk 4 (`CapitalAdvisor` / `--cycle advise`)** & Desk 1 post-scan | Status Reporter, Operator | Per execution run / manual trigger |
| `reports/PROFIT_LEDGER.md`, `LOSS_LEDGER.md`, `TRADE_VISUAL_JOURNAL.md`, `TRAINING_DASHBOARD.md` | SQLite projection exporters (`DatabaseManager`, `ReadinessGate`) | Status Reporter, Operator | After ledger mutation |

**Strict Read-Only Guarantee**: `CapitalAdvisor` and `StatusTableReporter` NEVER write to SQLite trade ledgers, `config/macro_bias.json`, or `config/active_filters.json`.

---

## 2. Immutable Risk & Safety Constants (LOCKED)

The Gemini Investment Council, scripts, and runtime filters are **strictly prohibited** from loosening or mutating any of the following institutional constants (`config/bankroll_policy.json` & risk engines):

1. **Sandbox Starting Capital**: `$100.00` (`sandbox_starting_capital = 100.0`).
2. **Hard Equity Drawdown Floor**: `$60.00` (`max_drawdown_dollars = 40.0`, `hard_equity_floor = 60.0`). Breaching `<= $60.00` triggers `DRAWDOWN_CIRCUIT_BREAKER` and forces `CapitalAdvisor` into `HALTED_EQUITY_SHIELD` (`$0.00` risk, `0.0 lots`).
3. **Per-Trade Risk Limits**:
   - Standard Target Risk: `1.50%` (`<= $1.50` on `$100`).
   - Absolute Hard Cap Risk: `2.00%` (`<= $2.00` on `$100`). Minimum lot risk above `$2.00` MUST disqualify the setup.
4. **Jump-Index Gap-Slippage Buffer**: **`1.50x`** multiplier (`JD10`, `JD25`, `JD50`, `JD75`, `JD100`). Always included in viability and lot sizing.
5. **Account Concurrency & Heat Caps**:
   - `TRAINING_CALIBRATION`: Up to `3` concurrent open/pending paper trades, strictly `<= 1` per uncorrelated bucket (`JUMP_FAMILY`, `VOL_1S_FAMILY`, `STEP_CLASSIC_FAMILY`), combined open/pending heat `<= $4.50` (`4.5%`).
   - `LIVE_READY`: Locked to `1` concurrent position (`<= $1.50` target / `<= $2.00` hard cap).
6. **M15 Intraday Nano-Lot Viability Rule**:
   - Evaluated using `1.5 * ATR_14_M15 * jump_mult * min_lot * point_value <= $2.00` (never inflated by wide `H4` invalidation distances).
7. **Hard Macro Invalidation & Auto-Cancellation Invariant**:
   - Any `PENDING_ENTRY` order whose entry band or stop-loss breaches the latest authoritative `key_invalidation_level` in `config/macro_bias.json` MUST be auto-cancelled to `CANCELLED_MACRO_INVALIDATED` at the start of every Execution Desk run:
     - `BEARISH`: invalid if `macro_invalidation <= order.entry_max` OR `macro_invalidation <= order.sl_price`
     - `BULLISH`: invalid if `macro_invalidation >= order.entry_min` OR `macro_invalidation >= order.sl_price`
   - New candidate setups whose entry band or SL violates `key_invalidation_level` are rejected prior to submission.
8. **Synthetic Candle Hard Block**:
   - Every candle DataFrame fetch records provenance `data_source in {"live_ws", "sqlite_cache", "synthetic"}`.
   - Orders and live actionable `CapitalAdvisor` trade tickets MUST NEVER be emitted from `"synthetic"` candles.

---

## 3. Gemini Council Schema-Clamped Self-Tuning Sandbox

During the 23-day autonomous run, Desk 3 (`PostMortemManager` + `GeminiCouncil`) may automatically adjust **only bounded soft strategy parameters** in `config/active_filters.json`:

| Mutable Soft Parameter | Hard Clamp Range | Purpose |
| :--- | :--- | :--- |
| `min_sweep_confirmation_candles` | `[2, 4]` (integer) | Minimum confirmation candles after liquidity sweep |
| `min_rr_ratio` | `[2.0, 3.5]` (float) | Minimum planned Risk:Reward ratio |
| `entry_zone_m15_atr_width` | `[0.25, 1.00]` (float) | Pullback entry zone band multiplier (`* ATR_14_M15`) |
| `knn_min_win_rate` | `[0.40, 0.65]` (float) | k-NN historical analog minimum win rate gate |
| `revenge_cooldown_hours` | `[1.0, 12.0]` (float) | Post-loss symbol cooldown hours |
| `atr_sl_buffer_multiplier` | `[0.50, 1.50]` (float) | Extra ATR stop buffer added for sweep/jump volatility |

- **Immutable Blocked Fields**: Any attempt by an AI payload or override to touch `hard_equity_floor`, `sandbox_starting_capital`, `max_drawdown_dollars`, `live_ready_risk_percent`, `live_hard_cap_risk_percent`, `jump_slippage_multiplier`, `require_macro_bias_alignment`, `block_synthetic_candles`, or `max_concurrent_positions` is stripped, ignored, and logged in `council_mutation_audit`.
- Every soft adjustment records `{timestamp, trade_id, symbol, parameter, before, requested, after, clamped}` into `config/active_filters.json` (`council_mutation_audit`) and logs into `council_journal` / `data/COUNCIL_NOTES.md`.

---

## 4. Workflow Isolation & Git Push Guardrail

1. Every GitHub Actions workflow declares an isolated `concurrency.group` with `cancel-in-progress: false`:
   - `1. Execution & Risk Desk (5m)`: `group: desk-execution` (`schedule: "*/5 * * * *"`, `repository_dispatch: run-hourly-desk`, `workflow_dispatch`)
   - `2. Macro & Regime Desk (4-Hour)`: `group: desk-macro`
   - `3. Investment Council & Vault (Daily)`: `group: desk-council`
   - `4. On-Demand Capital Advisor (Manual)`: `group: desk-advisor`
2. Every commit step runs a 3-attempt `git pull --rebase --autostash origin main && git push origin main` retry loop to prevent 5-minute / 4-hour / daily git push collisions.
3. No credentials, `.env`, `*.pem`, or `*.key` files may ever be tracked in git.

---

## 5. Convergence Exit Verification Gates (Gates 1–10)

All 10 binary exit gates must pass simultaneously in one uninterrupted verification pass before deployment:
1. `SYSTEM_CONTRACT.md` present & all invariants documented.
2. `python main.py --cycle macro` exits `0` with valid `config/macro_bias.json`.
3. `python main.py --cycle execute --capital 100` exits `0`, reconciles `PENDING_ENTRY` vs macro invalidations, deduplicates M15 bar evaluations, and never places synthetic trades.
4. `python main.py --cycle advise --capital 100` exits `0`; actionable viable trades outrank `NEUTRAL_NO_TRADE`; synthetic candles are blocked.
5. Gemini Council dry-run updates only bounded soft thresholds within clamped ranges and rejects immutable mutations with audit logs.
6. `python main.py --cycle status` renders Tables 1–5 with zero cross-table contradictions.
7. All `.github/workflows/*.yml` parse as valid YAML with isolated `concurrency.group`, `cancel-in-progress: false`, and `--autostash` rebase push loops.
8. Zero secrets in tracked git files; `.gitignore` covers `.env`, `*.pem`, `*.key`, and local credential patterns.
9. `PYTHONPATH=. pytest -v tests/` passes `100%` including `tests/test_system_invariants.py`.
10. Working tree clean (`git status`) and `HEAD == origin/main`.
