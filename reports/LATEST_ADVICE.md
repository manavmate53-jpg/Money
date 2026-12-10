# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-10 17:57:41 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 19/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `54` W+L trades (`31W / 23L / 7BE`)
- **Rolling Win Rate**: **57.4%**
- **Profit Factor**: **0.52** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.66**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`STANDBY`** *(0/15 instruments passed all $100 execution gates)*
- **Directional Bias**: **NEUTRAL_NO_TRADE**
- **Market Regime**: `STANDBY_NO_ACTIONABLE_SETUP`
- **Primary Strategy**: `NONE`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.0 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.00`** | **0.0%** of $100 equity |
| **Required Margin** | `$0.00` | Leverage 1:1000 |
| **Entry Zone** | **`STANDBY (0/15 Actionable Setups)`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`N/A (Standby)`** | 0.00 points distance |
| **Take Profit 1 (TP1)** | **`N/A (Standby)`** | Planned R:R: **N/A (No Active Setup)** |
| **Take Profit 2 (TP2)** | **`N/A (Standby)`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`N/A (Standby)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **N/A (Awaiting Valid Entry)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- STEPINDEX: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3162.46; awaiting 3-candle hold; POI: H4 BULLISH_OB [3082.58-3167.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3167.82-3262.75] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3167.82; Pure PA: Support-to-Resistance polarity flip @ 3162.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.36; awaiting 3-candle hold; Liquidity: PDH swept at 25.71 (4-candle hold); M15 MSS: Bearish body close shift below 25.83; POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: MACRO_INVALIDATED: Liquidity: SSL swept at 991066.53 (3-candle hold); POI: H4 BULLISH_FVG [982616.13-983983.21] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [991533.51-994166.09] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 995878.83; MACRO_INVALIDATED: BULLISH entry zone [992095.39-992828.64] reaches/falls below H4 invalidation 995878.83
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 235656.43 (2-candle hold); POI: M15 BULLISH_FVG [235676.19-235908.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [238392.34-239340.44] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 238744.91; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory M15 candle close confirmation and a minimum of 3 sweep candles prior to entering limit pullbacks on Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3162.46; awaiting 3-candle hold; POI: H4 BULLISH_OB [3082.58-3167.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3167.82-3262.75] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3167.82; Pure PA: Support-to-Resistance polarity flip @ 3162.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.36; awaiting 3-candle hold; Liquidity: PDH swept at 25.71 (4-candle hold); M15 MSS: Bearish body close shift below 25.83; POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: SSL swept at 991066.53 (3-candle hold); POI: H4 BULLISH_FVG [982616.13-983983.21] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [991533.51-994166.09] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 995878.83; MACRO_INVALIDATED: BULLISH entry zone [992095.39-992828.64] reaches/falls below H4 invalidation 995878.83
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 235656.43 (2-candle hold); POI: M15 BULLISH_FVG [235676.19-235908.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [238392.34-239340.44] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 238744.91; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9828.63 (2-candle hold); POI: H4 BULLISH_FVG [9794.88-9797.06] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [9816.81-9821.01] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9794.88; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2501.95 (5-candle hold); POI: M15 BULLISH_OB [2513.98-2535.06] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2623.41-2692.43] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 2363.18; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2298.10-2349.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2464.90-2600.04] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2385.11; Pure PA: Support-to-Resistance polarity flip @ 2366.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 88548.60; awaiting 3-candle hold; Liquidity Watch: PDH wicked at 88631.13; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [88527.59-88675.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88617.55; Pure PA: Support-to-Resistance polarity flip @ 88542.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120513.62; Pure PA: Support-to-Resistance polarity flip @ 121101.81; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 65989.72; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [66010.73-66079.51] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 42927.81; POI: H4 BULLISH_IFVG [43667.39-43893.80] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 505.86; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [497.84-501.69] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [495.15-507.96] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 498.48; Pure PA: Support-to-Resistance polarity flip @ 510.80
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 16155.21 (3-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16223.53; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [5547.40-5559.94] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5555.74; Pure PA: Support-to-Resistance polarity flip @ 5581.73; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

