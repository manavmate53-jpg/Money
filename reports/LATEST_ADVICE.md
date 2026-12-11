# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-11 17:03:53 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 20/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3227.95 (4-candle hold); POI: H4 BULLISH_IFVG [3118.03-3179.41] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [25.64-25.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 977956.78 (3-candle hold); POI: H4 BULLISH_FVG [975865.76-978034.97] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [980890.39-981223.38] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 982709.27; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Hurst/ADX Chop Gate: Blocked entry in RANDOM_WALK_CHOP (H=0.528, ADX=14.0, ER=0.15)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Mandate that no limit pullback order be executed without a confirmed M15 inducement sweep and at least 3 displacement candles respecting the H4 bias.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3227.95 (4-candle hold); POI: H4 BULLISH_IFVG [3118.03-3179.41] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [25.64-25.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 977956.78 (3-candle hold); POI: H4 BULLISH_FVG [975865.76-978034.97] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [980890.39-981223.38] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 982709.27; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Hurst/ADX Chop Gate: Blocked entry in RANDOM_WALK_CHOP (H=0.528, ADX=14.0, ER=0.15)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9772.37 (2-candle hold); POI: H4 BULLISH_FVG [9760.55-9790.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9794.88-9797.06] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9783.88; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ75V**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 2557.84 (2-candle hold); POI: H4 BULLISH_IFVG [2507.03-2518.83] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2603.01-2623.41] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2555.72; Pure PA: Support-to-Resistance polarity flip @ 2553.50; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [2605.38-2610.84] reaches/exceeds H4 invalidation 2603.19
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2274.95-2340.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2337.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDL swept at 88364.23 (4-candle hold); M15 MSS: Bullish body close shift above 88474.64; POI: H1 BULLISH_IFVG [88471.24-88481.44] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88474.64; Pure PA: Support-to-Resistance polarity flip @ 88489.04; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.29R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 120875.02; Pure PA: Support-to-Resistance polarity flip @ 121101.81; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 65534.06; POI: M15 BULLISH_IFVG [64915.36-65161.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 65504.78; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 40446.18 (4-candle hold); POI: H1 BULLISH_IFVG [40921.73-40961.72] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [41695.87-41790.49] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [41019.54-41109.49] reaches/falls below H4 invalidation 43357.62
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [497.06-498.88] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [501.32-504.71] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 498.48; Pure PA: Support-to-Resistance polarity flip @ 498.28; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: PDL swept at 16151.10 (4-candle hold); Liquidity: BSL swept at 16235.84 (2-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16223.44; Pure PA: Support-to-Resistance polarity flip @ 16249.32; MACRO_INVALIDATED: BEARISH entry zone [16289.54-16297.82] reaches/exceeds H4 invalidation 16223.44
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 10.90 pt SL risks $2.18 (2.2%), exceeding $2.00 hard cap.

