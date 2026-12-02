# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 05:37:51 UTC***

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
| **Recommended Lot Size** | **`2.56 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`29.11 - 29.21`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`29.50`** | 0.39 points distance |
| **Take Profit 1 (TP1)** | **`28.13`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`27.55`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`28.72 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.3 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H1 BULLISH_FVG [28.71-29.00] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [29.56-29.89] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 50.0% win rate, +0.44R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce minimum hold time before break-even activation on Jump Indices to prevent premature stopouts on minor retracements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 3776.75 (4-candle hold); POI: H1 BULLISH_OB [3709.44-3798.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3798.45; Pure PA: Support-to-Resistance polarity flip @ 3789.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [951883.98-956461.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [960951.07-963153.66] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 964147.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 229508.09 (5-candle hold); POI: H4 BULLISH_IFVG [230959.97-231809.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [232995.96-233939.83] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 231942.20; Pure PA: Support-to-Resistance polarity flip @ 233939.83; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9737.23 (4-candle hold); M15 MSS: Bearish body close shift below 9720.92; POI: H1 BULLISH_OB [9687.41-9710.99] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9710.06; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=4.14, H4 conf=0.72); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=15.0% < 42% or avg_r=-0.47R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 3093.53; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [3082.90-3093.53] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [3103.78-3115.13] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3092.79; Pure PA: Support-to-Resistance polarity flip @ 3093.53; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [1935.52-2028.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2047.41-2063.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2038.96; MACRO_INVALIDATED: BULLISH SL 1980.65 sits beyond H4 invalidation 2000.71
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 158.69 pt SL (x1.50 Jump gap buffer=238.03 pt) risks $2.38 (2.4%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 117915.73 (2-candle hold); POI: M15 BULLISH_IFVG [117658.47-117950.82] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 118551.14; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 72369.80 (2-candle hold); POI: H1 BULLISH_IFVG [71912.06-72336.62] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [73352.80-73553.06] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 41756.20 (2-candle hold); POI: H1 BEARISH_OB [42235.76-43016.63] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42443.78
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 4.18 pt SL risks $2.09 (2.1%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 15791.29 (2-candle hold); POI: H4 BULLISH_IFVG [15713.30-15752.54] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 15736.13; Pure PA: Support-to-Resistance polarity flip @ 15752.54; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5551.72-5561.63] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5571.18-5583.20] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

