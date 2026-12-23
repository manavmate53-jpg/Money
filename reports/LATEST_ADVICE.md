# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-23 00:03:26 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2881.42; awaiting 3-candle hold; Liquidity: EQH swept at 2900.70 (3-candle hold); POI: H4 BULLISH_FVG [2843.03-2857.46] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2864.36; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [29.80-30.03] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [30.16-30.24] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 29.80; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQL swept at 1021679.96 (4-candle hold); POI: H4 BULLISH_IFVG [1020336.31-1021796.99] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021426.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 245102.04; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 246360.08; POI: H1 BULLISH_FVG [243963.18-245003.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 245100.85; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2881.42; awaiting 3-candle hold; Liquidity: EQH swept at 2900.70 (3-candle hold); POI: H4 BULLISH_FVG [2843.03-2857.46] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2864.36; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [29.80-30.03] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [30.16-30.24] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 29.80; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 1021679.96 (4-candle hold); POI: H4 BULLISH_IFVG [1020336.31-1021796.99] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021426.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 245102.04; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 246360.08; POI: H1 BULLISH_FVG [243963.18-245003.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 245100.85; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9968.55 (5-candle hold); POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9957.99-9960.54] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2880.19 (4-candle hold); POI: H1 BULLISH_IFVG [2893.35-2897.91] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2953.54 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2908.61; Pure PA: Support-to-Resistance polarity flip @ 2908.41; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [2175.23-2209.74] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2230.28 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2175.23
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [86097.93-86413.25] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [86515.95-86835.68] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQH swept at 123741.12 (4-candle hold); POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [123059.21-123917.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 123638.32; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 60838.09 (2-candle hold); POI: H4 BULLISH_IFVG [59930.52-59964.03] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [60938.47-61566.60] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [43650.62-43821.32] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [43837.31-43967.41] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43506.64
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 4.42 pt SL risks $2.21 (2.2%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 16052.411 resting in front of Bullish POI; POI: M15 BEARISH_FVG [16970.98-16986.26] (NO_IDM_NEEDED)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5608.21-5645.92] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [5618.70-5624.33] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5624.33; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

