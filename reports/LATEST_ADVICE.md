# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-23 15:23:14 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 32/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: SSL swept at 2853.40 (4-candle hold); POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3089.69 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2883.34; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity: SSL swept at 28.55 (3-candle hold); POI: M15 BEARISH_OB [28.83-29.13] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 28.59; Pure PA: Support-to-Resistance polarity flip @ 28.69; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: PDH swept at 1021426.21 (4-candle hold); POI: M15 BULLISH_OB [1017383.06-1019060.66] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: MACRO_INVALIDATED: Liquidity: P4HH swept at 249167.98 (3-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247980.25; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH SL 251638.74 sits beyond H4 invalidation 250964.41

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2853.40 (4-candle hold); POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3089.69 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2883.34; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 28.55 (3-candle hold); POI: M15 BEARISH_OB [28.83-29.13] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 28.59; Pure PA: Support-to-Resistance polarity flip @ 28.69; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 1021426.21 (4-candle hold); POI: M15 BULLISH_OB [1017383.06-1019060.66] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 249167.98 (3-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247980.25; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH SL 251638.74 sits beyond H4 invalidation 250964.41
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9948.88-9970.26] (CLEAR_DIRECT_POI); Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2828.04; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2831.47-2833.52] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2954.62 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2863.69
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2257.50-2287.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2230.28; Pure PA: Support-to-Resistance polarity flip @ 2290.18
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 86152.89; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [85844.60-86052.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [86316.99-86331.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 86152.45; Pure PA: Support-to-Resistance polarity flip @ 86197.94; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 123894.12; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [123771.56-123898.56] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 123776.52; Pure PA: Support-to-Resistance polarity flip @ 123638.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [58200.68-59118.04] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [60062.11-60301.71] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 60003.67
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 42597.16; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [41135.95-41817.70] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [42597.16-43163.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42602.22
- **R_100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [356.42-360.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 345.62
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 16677.34 (3-candle hold); M15 MSS: Bullish body close shift above 16717.77; POI: H4 BULLISH_OB [16532.19-16627.10] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16807.45; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5521.69 (3-candle hold); POI: H4 BULLISH_IFVG [5486.56-5488.83] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5554.98-5565.28] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

