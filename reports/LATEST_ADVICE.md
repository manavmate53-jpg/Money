# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 08:22:49 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `43` W+L trades (`24W / 19L / 7BE`)
- **Rolling Win Rate**: **55.8%**
- **Profit Factor**: **0.52** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.08**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: BSL Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.08 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`27.18 - 27.31`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`27.66`** | 0.48 points distance |
| **Take Profit 1 (TP1)** | **`25.74`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`25.00`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`26.70 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.0 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: BSL swept at 27.55 (4-candle hold)
- POI: H4 BULLISH_FVG [26.41-26.67] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [27.59-28.26] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 26.89
- Pure PA: Support-to-Resistance polarity flip @ 27.26
- k-NN Analogs (k=20): 55.0% win rate, +0.52R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict lot sizing caps limiting margin usage to under 1.0% per trade and mandate waiting for a confirmed M15 sweep candle close beyond internal liquidity pools before executing limit pullback entries.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3190.27-3226.23] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3282.63; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2791.49 pt SL risks $13.96 (14.0%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [239463.25-239664.39] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [242284.30-243085.25] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 239921.23; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 9732.77; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [9712.49-9728.26] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9732.77-9747.28] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9732.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: MACRO_INVALIDATED: Liquidity: BSL swept at 2752.05 (4-candle hold); POI: M15 BULLISH_IFVG [2702.68-2712.30] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2737.10; MACRO_INVALIDATED: BEARISH SL 2763.13 sits beyond H4 invalidation 2752.05
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2117.55 (2-candle hold); POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2123.33-2146.14] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2155.55; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 88794.50; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [88728.27-88744.54] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [88863.50-88924.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 88749.07; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDH swept at 117751.88 (2-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 116823.55; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 68124.55; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BEARISH_OB [68829.95-69665.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 68447.31; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 41747.30 (2-candle hold); POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 41754.24; Pure PA: Support-to-Resistance polarity flip @ 42501.06; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 497.59; awaiting 2-candle hold; Liquidity Watch: PDH wicked at 499.58; awaiting 2-candle hold; POI: H1 BULLISH_OB [494.06-504.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [498.96-505.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 489.79; Pure PA: Support-to-Resistance polarity flip @ 501.78
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 29.29 pt SL risks $5.86 (5.9%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5548.60 (3-candle hold); M15 MSS: Bullish body close shift above 5532.19; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5545.91; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

