# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-22 21:47:42 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2892.73; awaiting 3-candle hold; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3010.32 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 27.61 resting in front of Bullish POI; Candlestick Trigger: BULLISH_ENGULFING
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQH swept at 1025295.17 (3-candle hold); POI: H4 BULLISH_IFVG [1020336.31-1021796.99] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021426.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: SSL swept at 247691.78 (2-candle hold); Liquidity Watch: P4HH wicked at 247923.33; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [245400.84-247397.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 247397.74; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2892.73; awaiting 3-candle hold; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3010.32 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 27.61 resting in front of Bullish POI; Candlestick Trigger: BULLISH_ENGULFING
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 1025295.17 (3-candle hold); POI: H4 BULLISH_IFVG [1020336.31-1021796.99] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021426.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 247691.78 (2-candle hold); Liquidity Watch: P4HH wicked at 247923.33; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [245400.84-247397.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 247397.74; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9968.55 (2-candle hold); POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9957.99-9960.54] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2880.19 (4-candle hold); Liquidity Watch: BSL wicked at 2908.61; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2893.35-2897.91] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2953.54 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2908.61; Pure PA: Support-to-Resistance polarity flip @ 2908.41; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2145.41-2190.26] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2192.08-2214.28] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2146.87; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [85844.60-86052.50] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [86097.93-86413.25] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85994.50
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQL swept at 123010.15 (2-candle hold); POI: H4 BULLISH_OB [120835.43-123090.28] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [123059.21-123917.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 123059.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 60838.09; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [59930.52-59964.03] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [60938.47-61566.60] (IDM_SWEPT_CONFIRMED)
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 43650.62 (3-candle hold); POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_FVG [43470.85-43527.44] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43506.64; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [378.20-381.93] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 367.35; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.50R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 16052.411 resting in front of Bullish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 14.44 pt SL risks $2.89 (2.9%), exceeding $2.00 hard cap.

