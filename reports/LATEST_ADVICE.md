# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-22 20:17:27 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: EQH swept at 2971.29 (4-candle hold); POI: H4 BULLISH_FVG [2910.81-2941.05] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3069.54-3132.84] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2921.87; Pure PA: Support-to-Resistance polarity flip @ 2987.86; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 29.55 (5-candle hold); Inducement Warning: Unswept IDM at 27.61 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 28.59; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQL swept at 1021679.96 (4-candle hold); Liquidity: P4HH swept at 1024168.67 (2-candle hold); POI: H4 BULLISH_IFVG [1020336.31-1021796.99] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1021426.21; Pure PA: Support-to-Resistance polarity flip @ 1027707.11; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [245663.54-246085.88] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 247397.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2971.29 (4-candle hold); POI: H4 BULLISH_FVG [2910.81-2941.05] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3069.54-3132.84] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2921.87; Pure PA: Support-to-Resistance polarity flip @ 2987.86; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 29.55 (5-candle hold); Inducement Warning: Unswept IDM at 27.61 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 28.59; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 1021679.96 (4-candle hold); Liquidity: P4HH swept at 1024168.67 (2-candle hold); POI: H4 BULLISH_IFVG [1020336.31-1021796.99] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1021426.21; Pure PA: Support-to-Resistance polarity flip @ 1027707.11; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [245663.54-246085.88] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 247397.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [9956.76-9973.17] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [2828.36-2843.55] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 2953.54 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2847.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2172.05 (4-candle hold); POI: H1 BULLISH_FVG [2085.80-2131.10] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2161.86-2167.16] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2120.43; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 86115.36; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [85844.60-86052.50] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [86097.93-86413.25] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 85994.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDL swept at 122209.05 (2-candle hold); Liquidity Watch: P4HH wicked at 122432.53; awaiting 2-candle hold; POI: H4 BULLISH_FVG [120549.27-121074.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [123059.21-123917.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 123059.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [59930.52-59964.03] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [60370.50-60521.45] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 43152.27 (4-candle hold); POI: H4 BULLISH_FVG [43506.64-43584.98] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [43400.08-43681.00] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 43506.64; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.20R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 360.64 (2-candle hold); POI: H4 BEARISH_FVG [363.81-363.84] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 363.84; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 39.47 pt SL risks $7.89 (7.9%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5608.21-5645.92] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5645.92-5658.67] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5636.99; Pure PA: Support-to-Resistance polarity flip @ 5659.16; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

