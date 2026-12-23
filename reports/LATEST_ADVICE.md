# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-23 11:36:28 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2817.62 (5-candle hold); POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3069.54-3132.84] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2883.34; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: MACRO_INVALIDATED: Liquidity: PDH swept at 28.59 (3-candle hold); POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [28.29-28.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.69; Candlestick Trigger: BEARISH_ENGULFING; MACRO_INVALIDATED: BEARISH entry zone [28.30-28.47] reaches/exceeds H4 invalidation 27.68
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQL swept at 1016684.85 (4-candle hold); Liquidity: P4HH swept at 1019607.27 (2-candle hold); M15 MSS: Bullish body close shift above 1015341.31; POI: H1 BULLISH_FVG [1015300.49-1016965.32] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1015201.98; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 248020.83; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [245400.84-247397.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247980.25; Pure PA: Support-to-Resistance polarity flip @ 247415.82; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2817.62 (5-candle hold); POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3069.54-3132.84] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2883.34; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: MACRO_INVALIDATED: Liquidity: PDH swept at 28.59 (3-candle hold); POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [28.29-28.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.69; Candlestick Trigger: BEARISH_ENGULFING; MACRO_INVALIDATED: BEARISH entry zone [28.30-28.47] reaches/exceeds H4 invalidation 27.68
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 1016684.85 (4-candle hold); Liquidity: P4HH swept at 1019607.27 (2-candle hold); M15 MSS: Bullish body close shift above 1015341.31; POI: H1 BULLISH_FVG [1015300.49-1016965.32] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1015201.98; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 248020.83; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [245400.84-247397.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247980.25; Pure PA: Support-to-Resistance polarity flip @ 247415.82; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2828.04 (5-candle hold); POI: H1 BULLISH_IFVG [2863.51-2868.28] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2895.33-2898.57] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2885.25; Pure PA: Support-to-Resistance polarity flip @ 2904.32; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2257.50-2287.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 86436.59 (3-candle hold); POI: H4 BULLISH_IFVG [85844.60-86052.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [86515.95-86835.68] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 86152.45; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 123894.12 (2-candle hold); POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [123621.78-123729.44] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 123284.37; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 60087.05 (2-candle hold); M15 MSS: Bearish body close shift below 59678.39; POI: H4 BULLISH_BREAKER [58200.68-59118.04] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [60938.47-61566.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 59106.27; Pure PA: Support-to-Resistance polarity flip @ 59521.15; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 43025.41; POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43470.30-43854.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43143.60; Pure PA: Support-to-Resistance polarity flip @ 43324.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [348.21-349.01] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [356.42-360.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 352.66
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16532.19-16627.10] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5504.11-5571.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5554.98-5565.28] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)

