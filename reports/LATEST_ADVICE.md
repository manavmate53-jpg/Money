# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-22 18:26:09 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 31/30)`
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
- JD75: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [2957.09-2974.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2945.58; Pure PA: Support-to-Resistance polarity flip @ 2987.86; MACRO_INVALIDATED: BEARISH entry zone [3066.97-3079.32] reaches/exceeds H4 invalidation 3019.39
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [28.59-28.81] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [29.06-29.12] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 28.59; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.15R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 1022432.23; awaiting 2-candle hold; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1018553.64; Pure PA: Support-to-Resistance polarity flip @ 1021796.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: PDL swept at 245102.04 (2-candle hold); POI: H4 BULLISH_FVG [244652.98-245003.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 247397.74; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [2957.09-2974.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2945.58; Pure PA: Support-to-Resistance polarity flip @ 2987.86; MACRO_INVALIDATED: BEARISH entry zone [3066.97-3079.32] reaches/exceeds H4 invalidation 3019.39
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [28.59-28.81] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [29.06-29.12] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 28.59; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.15R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 1022432.23; awaiting 2-candle hold; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1018553.64; Pure PA: Support-to-Resistance polarity flip @ 1021796.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 245102.04 (2-candle hold); POI: H4 BULLISH_FVG [244652.98-245003.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 247397.74; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9944.12 (4-candle hold); M15 MSS: Bullish body close shift above 9950.43; POI: H4 BULLISH_IFVG [9919.57-9946.78] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9950.27-9960.73] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2908.61 (4-candle hold); POI: M15 BULLISH_OB [2862.60-2875.43] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2880.60; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2172.05 (4-candle hold); POI: H4 BULLISH_FVG [2120.43-2129.31] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2167.50-2213.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2120.43; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.64R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 85776.56 (4-candle hold); POI: H4 BULLISH_BREAKER [85569.19-85844.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [86097.93-86413.25] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85962.43; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.12R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [120549.27-121074.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [121724.31-122330.60] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 122016.54; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [59930.52-59964.03] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [60938.47-61566.60] (IDM_SWEPT_CONFIRMED)
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 352.36 pt SL risks $3.52 (3.5%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 366.30 (2-candle hold); POI: M15 BULLISH_OB [363.84-366.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [378.20-381.93] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 372.26; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [16512.34-16532.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16640.45; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [5608.21-5645.92] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5645.92-5658.67] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5636.99; Pure PA: Support-to-Resistance polarity flip @ 5652.34

