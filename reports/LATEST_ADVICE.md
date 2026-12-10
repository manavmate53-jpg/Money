# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-10 21:47:32 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 20/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `56` W+L trades (`33W / 23L / 7BE`)
- **Rolling Win Rate**: **58.9%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.16**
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
- JD75: H1_M15_UNALIGNED: POI: H4 BEARISH_BREAKER [3082.58-3167.82] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3082.58; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 26.15 (4-candle hold); POI: H1 BULLISH_IFVG [25.73-25.83] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [982616.13-983983.21] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 991066.53; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQL swept at 235039.08 (2-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [234765.17-236270.50] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 238744.91; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the break-even and profit-locking mechanism to allow price at least 1.0R of unhindered expansion before activating tight structural trailing stops.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BEARISH_BREAKER [3082.58-3167.82] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3082.58; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 26.15 (4-candle hold); POI: H1 BULLISH_IFVG [25.73-25.83] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [982616.13-983983.21] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 991066.53; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 235039.08 (2-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [234765.17-236270.50] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 238744.91; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9792.28 (3-candle hold); POI: H4 BULLISH_FVG [9760.55-9790.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9798.68-9812.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9794.88; Pure PA: Support-to-Resistance polarity flip @ 9797.06; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.05 on 1HZ75V with 41.22 pt SL risks $2.06 (2.1%), exceeding $2.00 hard cap.
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2328.00-2442.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2464.90-2600.04] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2388.46; Pure PA: Support-to-Resistance polarity flip @ 2464.90; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 88665.08; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [88527.59-88675.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88617.55; Pure PA: Support-to-Resistance polarity flip @ 88548.60; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 121172.90 (4-candle hold); POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120055.73; Pure PA: Support-to-Resistance polarity flip @ 121101.81; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_FVG [65880.13-65968.19] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 65989.72; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 43582.88; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 43465.57; POI: H4 BULLISH_IFVG [43141.20-43572.46] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [43868.36-44455.94] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43023.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 502.37 (4-candle hold); POI: H1 BULLISH_IFVG [497.84-501.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [495.15-507.96] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 498.48; Pure PA: Support-to-Resistance polarity flip @ 499.56; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16127.27-16197.55] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 5574.36; POI: H4 BULLISH_IFVG [5564.32-5581.73] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

