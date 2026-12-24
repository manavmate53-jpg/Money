# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-24 08:03:26 UTC***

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
- JD75: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2792.36-2834.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2883.34; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 29.70; awaiting 3-candle hold; Liquidity Watch: BSL wicked at 29.80; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [29.74-30.93] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 29.47; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 1016561.91 (4-candle hold); POI: H1 BULLISH_FVG [1015300.49-1016965.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Pure PA: Support-to-Resistance polarity flip @ 1018224.02; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: BSL swept at 249167.98 (4-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 249109.48; Pure PA: Support-to-Resistance polarity flip @ 248876.40; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2792.36-2834.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2883.34; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 29.70; awaiting 3-candle hold; Liquidity Watch: BSL wicked at 29.80; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [29.74-30.93] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 29.47; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 1016561.91 (4-candle hold); POI: H1 BULLISH_FVG [1015300.49-1016965.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Pure PA: Support-to-Resistance polarity flip @ 1018224.02; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 249167.98 (4-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 249109.48; Pure PA: Support-to-Resistance polarity flip @ 248876.40; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9949.25 (4-candle hold); POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9974.51-9998.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9970.26; Pure PA: Support-to-Resistance polarity flip @ 9976.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [2708.71-2728.92] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2404.24 (2-candle hold); POI: H4 BULLISH_IFVG [2371.71-2386.06] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2386.06-2452.98] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2401.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 85925.36; POI: H4 BULLISH_IFVG [85844.60-86052.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [85932.41-86153.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85994.50; Pure PA: Support-to-Resistance polarity flip @ 86153.09; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [118744.81-120320.59] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120549.27-121074.03] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 120940.63; MACRO_INVALIDATED: BULLISH entry zone [120292.46-120390.44] reaches/falls below H4 invalidation 122389.10
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 56029.49; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 57335.84; POI: H4 BULLISH_FVG [55754.38-56030.16] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [56143.99-57312.88] (NO_IDM_NEEDED)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 44141.02 (3-candle hold); POI: H4 BULLISH_FVG [43082.91-43171.82] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [43537.24-43659.38] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43082.91; Pure PA: Support-to-Resistance polarity flip @ 43324.29; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: MACRO_INVALIDATED: Liquidity: BSL swept at 345.66 (3-candle hold); POI: H1 BULLISH_FVG [336.69-341.06] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [344.02-344.91] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 338.65; Pure PA: Support-to-Resistance polarity flip @ 345.62; MACRO_INVALIDATED: BEARISH SL 350.20 sits beyond H4 invalidation 345.62
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 16649.46 (4-candle hold); POI: M15 BULLISH_OB [16638.99-16654.66] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16640.45; Pure PA: Support-to-Resistance polarity flip @ 16669.90; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [5438.99-5458.88] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5458.88; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

