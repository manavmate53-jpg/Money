# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 08:03:00 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 11/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `25` W+L trades (`14W / 11L / 7BE`)
- **Rolling Win Rate**: **56.0%**
- **Profit Factor**: **0.40** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.60**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.7 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`28.78 - 28.88`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`29.15`** | 0.37 points distance |
| **Take Profit 1 (TP1)** | **`27.86`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`27.30`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`28.41 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.3 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_FVG [28.54-28.80] (IDM_SWEPT_CONFIRMED)
- POI: H4 BEARISH_FVG [29.56-29.89] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 70.0% win rate, +1.32R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce minimum hold time before break-even activation on Jump Indices to prevent premature stopouts on minor retracements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [3709.44-3798.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3874.79; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 960609.78 (2-candle hold); POI: H1 BULLISH_IFVG [958516.65-958733.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [960951.07-963153.66] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 964147.93; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 227605.49; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [228788.38-228943.23] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 229467.18; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [9687.41-9710.99] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9720.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 3115.62; POI: H4 BULLISH_IFVG [3082.90-3093.53] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [3120.70-3133.79] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3092.79; Pure PA: Support-to-Resistance polarity flip @ 3136.43; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2062.96-2090.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2088.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 156.08 pt SL (x1.50 Jump gap buffer=234.12 pt) risks $2.34 (2.3%), exceeding $2.00 hard cap.
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 415.89 pt SL (x1.50 Jump gap buffer=623.83 pt) risks $6.24 (6.2%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [71912.06-72336.62] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [73352.80-73553.06] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 72369.80; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 41667.99 (3-candle hold); POI: M15 BULLISH_FVG [41724.85-41787.28] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [41878.34-42544.60] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41756.20; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 378.51 (4-candle hold); POI: H4 BULLISH_IFVG [364.32-370.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [378.64-379.32] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15736.13; Pure PA: Support-to-Resistance polarity flip @ 15812.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5571.18-5583.20] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [5577.47-5595.22] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5583.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

