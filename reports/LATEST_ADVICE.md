# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-23 13:22:28 UTC***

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
- JD75: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 2850.62; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3089.69 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2853.40; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 28.55; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [28.56-28.59] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 28.59; Pure PA: Support-to-Resistance polarity flip @ 28.69; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1020110.44 (2-candle hold); POI: M15 BULLISH_OB [1017383.06-1019060.66] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 246119.91 (2-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247550.18; Pure PA: Support-to-Resistance polarity flip @ 247415.82; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 2850.62; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3089.69 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2853.40; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 28.55; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [28.56-28.59] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 28.59; Pure PA: Support-to-Resistance polarity flip @ 28.69; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1020110.44 (2-candle hold); POI: M15 BULLISH_OB [1017383.06-1019060.66] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 246119.91 (2-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247550.18; Pure PA: Support-to-Resistance polarity flip @ 247415.82; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 11.84 pt SL risks $2.37 (2.4%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2895.33; awaiting 3-candle hold; POI: H1 BULLISH_FVG [2848.50-2852.87] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 2954.62 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2863.69
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2290.18 (4-candle hold); POI: H4 BULLISH_IFVG [2257.50-2287.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 86152.89; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 86216.01; POI: H4 BULLISH_IFVG [85844.60-86052.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [86316.99-86331.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 86152.45; Pure PA: Support-to-Resistance polarity flip @ 86197.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [123895.30-124107.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123776.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 554.69 pt SL (x1.50 Jump gap buffer=832.04 pt) risks $8.32 (8.3%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 42597.16 (3-candle hold); POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [43002.85-43494.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 43324.29; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 344.62; awaiting 2-candle hold; POI: H4 BEARISH_FVG [356.42-360.64] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16532.19-16627.10] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16640.45; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.96 exceeds live advisor $1.50 (1.5%) ceiling

