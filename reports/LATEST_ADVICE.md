# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-03 11:03:36 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 12/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `28` W+L trades (`17W / 11L / 7BE`)
- **Rolling Win Rate**: **60.7%**
- **Profit Factor**: **0.60** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.77**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: BSL Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.38 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`29.46 - 29.57`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`29.88`** | 0.42 points distance |
| **Take Profit 1 (TP1)** | **`28.41`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`28.31`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`29.04 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: BSL swept at 29.57 (2-candle hold)
- POI: H1 BULLISH_FVG [29.13-29.47] (NO_IDM_NEEDED)
- POI: H1 BEARISH_IFVG [29.50-29.66] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 29.49
- Pure PA: Support-to-Resistance polarity flip @ 29.61
- k-NN Analogs (k=20): 55.0% win rate, +0.93R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce a hard max lot sizing cap of 0.50 per $100 fund across all Jump Indices to insulate against anomalous volatility spikes.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity Watch: P4HL wicked at 3527.23; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [3514.59-3521.89] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3572.41-3625.91] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3527.23; MACRO_INVALIDATED: BULLISH entry zone [3490.41-3499.33] reaches/falls below H4 invalidation 3761.33
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [958531.84-964622.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [966917.69-970470.94] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 962059.34; Pure PA: Support-to-Resistance polarity flip @ 967180.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [228210.56-229467.18] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [231347.76-231423.43] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 228149.41; Pure PA: Support-to-Resistance polarity flip @ 229467.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [9687.41-9710.99] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [9714.71-9736.52] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9713.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 3081.77 (2-candle hold); POI: H4 BULLISH_OB [2969.55-3026.44] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3122.56-3263.54] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3050.79; Pure PA: Support-to-Resistance polarity flip @ 3081.77; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 2224.27; POI: H4 BULLISH_OB [2071.57-2123.33] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2231.65-2231.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2188.55; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [89251.88-89443.98] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [89553.41-89743.58] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89314.21; Pure PA: Support-to-Resistance polarity flip @ 89531.45; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQL swept at 120506.28 (3-candle hold); POI: H4 BULLISH_IFVG [120017.84-120065.38] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 120126.18; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [72372.29-73129.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 73077.95; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [39915.91-39942.26] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [41044.34-42094.22] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 40554.31; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [384.32-391.01] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 399.82 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 392.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16092.23 (3-candle hold); POI: H4 BULLISH_IFVG [15957.02-15989.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16040.39; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 14.25 pt SL risks $2.85 (2.9%), exceeding $2.00 hard cap.

