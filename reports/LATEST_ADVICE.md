# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-24 04:22:35 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 33/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `79` W+L trades (`46W / 33L / 7BE`)
- **Rolling Win Rate**: **58.2%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$87.02**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2817.62; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2792.36-2798.41] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2778.94; Pure PA: Support-to-Resistance polarity flip @ 2834.80; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 31.34; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 30.93; POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [31.13-31.17] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 30.70; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.15R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [1015300.49-1016965.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Pure PA: Support-to-Resistance polarity flip @ 1019389.07; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 249167.98; awaiting 2-candle hold; Inducement Warning: Unswept IDM at 248281.76 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 249109.48

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2817.62; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2792.36-2798.41] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2778.94; Pure PA: Support-to-Resistance polarity flip @ 2834.80; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 31.34; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 30.93; POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [31.13-31.17] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 30.70; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.15R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [1015300.49-1016965.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Pure PA: Support-to-Resistance polarity flip @ 1019389.07; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 249167.98; awaiting 2-candle hold; Inducement Warning: Unswept IDM at 248281.76 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 249109.48
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9949.25 (3-candle hold); POI: H4 BEARISH_IFVG [9974.51-9998.66] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9957.34; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2728.92; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [2738.85-2748.99] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2748.99; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.12R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2328.36-2350.13] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2386.06-2452.98] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2342.28; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 85893.74; awaiting 3-candle hold; POI: H4 BULLISH_BREAKER [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [86115.36-86162.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85994.50; Pure PA: Support-to-Resistance polarity flip @ 86153.09; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [121281.27-122479.33] (NO_IDM_NEEDED); MACRO_INVALIDATED: BULLISH entry zone [121917.04-122008.67] reaches/falls below H4 invalidation 124548.57
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [57196.98-57860.75] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [58086.49-58365.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 57673.40; Pure PA: Support-to-Resistance polarity flip @ 58586.73; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 43832.25 (3-candle hold); POI: H4 BULLISH_FVG [43082.91-43171.82] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [43690.06-44087.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43082.91; Pure PA: Support-to-Resistance polarity flip @ 43531.98; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [43835.93-43941.69] reaches/exceeds H4 invalidation 42098.03
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 331.14 (5-candle hold); POI: H1 BULLISH_OB [332.80-336.69] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 418.06 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 345.62; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [16640.45-16774.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16640.45; Pure PA: Support-to-Resistance polarity flip @ 16702.02
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5472.79-5501.73] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5465.96; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

