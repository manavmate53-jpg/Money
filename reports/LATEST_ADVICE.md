# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-23 12:22:36 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2900.70; awaiting 3-candle hold; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3089.69 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2883.34; Pure PA: Support-to-Resistance polarity flip @ 2882.28
- JD100: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 28.55; awaiting 3-candle hold; Inducement Warning: Unswept IDM at 27.87 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [29.19-29.23] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 28.59; Pure PA: Support-to-Resistance polarity flip @ 28.69
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 1011766.01 (5-candle hold); POI: H4 BULLISH_IFVG [1019607.27-1019819.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1015357.51; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQH swept at 248020.83 (2-candle hold); M15 MSS: Bearish body close shift below 247005.04; POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247550.18; Pure PA: Support-to-Resistance polarity flip @ 247415.82; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2900.70; awaiting 3-candle hold; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3089.69 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2883.34; Pure PA: Support-to-Resistance polarity flip @ 2882.28
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 28.55; awaiting 3-candle hold; Inducement Warning: Unswept IDM at 27.87 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [29.19-29.23] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 28.59; Pure PA: Support-to-Resistance polarity flip @ 28.69
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 1011766.01 (5-candle hold); POI: H4 BULLISH_IFVG [1019607.27-1019819.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1015357.51; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 248020.83 (2-candle hold); M15 MSS: Bearish body close shift below 247005.04; POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247550.18; Pure PA: Support-to-Resistance polarity flip @ 247415.82; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 10013.23 (2-candle hold); POI: H4 BULLISH_OB [9948.88-9970.26] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2823.67 (5-candle hold); POI: H1 BULLISH_IFVG [2863.51-2868.28] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2895.33-2898.57] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2885.25; Pure PA: Support-to-Resistance polarity flip @ 2904.32; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2290.18; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 2302.03; POI: H4 BULLISH_IFVG [2257.50-2287.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQL swept at 86200.85 (3-candle hold); M15 MSS: Bearish body close shift below 86216.01; POI: H4 BULLISH_BREAKER [86097.93-86413.25] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [86316.99-86331.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 86152.45; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [123926.46-124113.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 123776.52; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 59345.36; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 59678.39; POI: H4 BULLISH_BREAKER [58200.68-59118.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [59512.16-59678.39] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 59106.27; Pure PA: Support-to-Resistance polarity flip @ 59521.15; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [42529.84-42753.19] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [43002.85-43494.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43143.60; Pure PA: Support-to-Resistance polarity flip @ 43324.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [356.42-360.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 352.66
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [16640.45-16774.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5527.46 (4-candle hold); POI: H4 BULLISH_IFVG [5504.11-5571.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5554.98-5565.28] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

