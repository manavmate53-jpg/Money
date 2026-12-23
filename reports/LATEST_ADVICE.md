# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-23 13:27:38 UTC***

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
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: H1_SSL Swept + 5-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.43 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.49`** | **1.49%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`28.15 - 28.29`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`27.88`** | 0.41 points distance |
| **Take Profit 1 (TP1)** | **`29.52`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`29.80`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`28.70 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.9 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: H1_SSL swept at 28.38 (5-candle hold)
- POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED)
- POI: M15 BEARISH_IFVG [28.56-28.59] (NO_IDM_NEEDED)
- Pure PA: Resistance-to-Support polarity flip @ 28.59
- Pure PA: Support-to-Resistance polarity flip @ 28.69
- k-NN Analogs (k=20): 60.0% win rate, +0.18R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 2850.62; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3089.69 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2853.40; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1020110.44 (2-candle hold); POI: M15 BULLISH_OB [1017383.06-1019060.66] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 246119.91 (2-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247980.25; Pure PA: Support-to-Resistance polarity flip @ 247415.82; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 11.89 pt SL risks $2.38 (2.4%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2895.33; awaiting 3-candle hold; POI: M15 BULLISH_OB [2821.10-2832.36] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 2954.62 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2863.69
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2290.18 (4-candle hold); POI: H4 BULLISH_IFVG [2257.50-2287.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 86152.89; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 86216.01; POI: H4 BULLISH_IFVG [85844.60-86052.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [86316.99-86331.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 86152.45; Pure PA: Support-to-Resistance polarity flip @ 86197.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [123926.46-124113.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 123776.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 440.75 pt SL (x1.50 Jump gap buffer=661.12 pt) risks $6.61 (6.6%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 42597.16 (3-candle hold); POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [43002.85-43494.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 43324.29; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 344.62; awaiting 2-candle hold; POI: H4 BEARISH_FVG [356.42-360.64] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16532.19-16627.10] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16640.45; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 5545.15; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5504.11-5571.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5554.98-5565.28] (NO_IDM_NEEDED); k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

