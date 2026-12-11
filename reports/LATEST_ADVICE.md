# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-11 20:37:32 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 21/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `57` W+L trades (`33W / 24L / 7BE`)
- **Rolling Win Rate**: **57.9%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.36**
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
- JD75: H1_M15_UNALIGNED: Liquidity: SSL swept at 3162.46 (3-candle hold); Liquidity Watch: P4HH wicked at 3183.01; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [3118.03-3179.41] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3167.82-3262.75] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3168.77; Pure PA: Support-to-Resistance polarity flip @ 3175.46; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: MACRO_INVALIDATED: Liquidity: SSL swept at 25.62 (4-candle hold); POI: H1 BULLISH_BREAKER [25.30-25.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Pure PA: Support-to-Resistance polarity flip @ 25.62; MACRO_INVALIDATED: BULLISH SL 25.02 sits beyond H4 invalidation 25.20
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_BREAKER [975950.19-977100.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [980890.39-981223.38] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 981201.67; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [237837.92-238059.43] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [241070.11-241185.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 238870.13; Pure PA: Support-to-Resistance polarity flip @ 240382.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Mandate that no limit pullback order be executed without a confirmed M15 inducement sweep and at least 3 displacement candles respecting the H4 bias.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 3162.46 (3-candle hold); Liquidity Watch: P4HH wicked at 3183.01; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [3118.03-3179.41] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3167.82-3262.75] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3168.77; Pure PA: Support-to-Resistance polarity flip @ 3175.46; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: MACRO_INVALIDATED: Liquidity: SSL swept at 25.62 (4-candle hold); POI: H1 BULLISH_BREAKER [25.30-25.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Pure PA: Support-to-Resistance polarity flip @ 25.62; MACRO_INVALIDATED: BULLISH SL 25.02 sits beyond H4 invalidation 25.20
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_BREAKER [975950.19-977100.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [980890.39-981223.38] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 981201.67; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [237837.92-238059.43] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [241070.11-241185.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 238870.13; Pure PA: Support-to-Resistance polarity flip @ 240382.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9774.40 (3-candle hold); M15 MSS: Bullish body close shift above 9783.72; POI: H4 BEARISH_IFVG [9794.88-9797.06] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9794.88; Pure PA: Support-to-Resistance polarity flip @ 9796.96; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2497.21; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2510.95; POI: H1 BULLISH_FVG [2465.65-2478.92] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2542.27-2569.50] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2490.60; Pure PA: Support-to-Resistance polarity flip @ 2518.83; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2280.15 (2-candle hold); POI: H4 BULLISH_OB [2274.95-2340.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2337.54; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 88477.84; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [88471.24-88481.44] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [88504.18-88569.63] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 88474.64; Pure PA: Support-to-Resistance polarity flip @ 88489.04; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120006.78; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 65396.98 (4-candle hold); POI: M15 BULLISH_IFVG [65335.30-65471.01] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 65504.78; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 41900.84 (4-candle hold); POI: H4 BULLISH_IFVG [40953.69-41952.82] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43023.94-43058.14] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42486.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 488.21 (2-candle hold); POI: H1 BULLISH_FVG [493.75-495.34] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 501.02 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 498.48; Pure PA: Support-to-Resistance polarity flip @ 497.08; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16223.44 (3-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16158.64; Pure PA: Support-to-Resistance polarity flip @ 16249.32; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 10.31 pt SL risks $2.06 (2.1%), exceeding $2.00 hard cap.

