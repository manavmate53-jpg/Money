# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 07:47:49 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `42` W+L trades (`24W / 18L / 7BE`)
- **Rolling Win Rate**: **57.1%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.69**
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
| **Recommended Lot Size** | **`2.43 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.49`** | **1.49%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`27.45 - 27.59`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`27.86`** | 0.41 points distance |
| **Take Profit 1 (TP1)** | **`26.22`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`26.14`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`27.04 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: BSL swept at 27.55 (4-candle hold)
- POI: H4 BULLISH_FVG [26.41-26.67] (NO_IDM_NEEDED)
- POI: H4 BEARISH_OB [28.26-29.18] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 27.21
- Pure PA: Support-to-Resistance polarity flip @ 27.26
- Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- k-NN Analogs (k=20): 55.0% win rate, +0.52R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Increase stop loss buffer by 0.5x ATR on all synthetic index limit entries to absorb sudden tick spikes.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 3286.90; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3190.27-3226.23] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [3321.81-3331.99] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3219.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [982616.13-983983.21] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.60R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [239463.25-239664.39] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [240788.44-241197.71] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 238884.23
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9735.36 (4-candle hold); POI: H1 BULLISH_OB [9691.94-9716.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9732.77-9747.28] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9725.13; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2752.05 (2-candle hold); POI: H1 BULLISH_OB [2674.43-2723.56] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2779.92-2859.10] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2737.10; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2123.33-2146.14] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2155.55; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 88607.97 (4-candle hold); Liquidity Watch: P4HH wicked at 88749.07; awaiting 3-candle hold; POI: M15 BULLISH_FVG [88655.75-88719.35] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [88863.50-88924.45] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88677.27; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 117888.94 (2-candle hold); M15 MSS: Bullish body close shift above 117881.47; POI: H4 BULLISH_OB [115451.19-116740.32] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117751.88; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 407.67 pt SL (x1.50 Jump gap buffer=611.50 pt) risks $6.12 (6.1%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 41838.26 (2-candle hold); POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 41754.24; Pure PA: Support-to-Resistance polarity flip @ 42501.06; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 498.96; awaiting 2-candle hold; POI: H1 BULLISH_OB [494.06-504.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [498.96-505.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 489.79; Pure PA: Support-to-Resistance polarity flip @ 501.78; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16414.89-16512.70] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16421.25; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 5548.60; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 5532.19; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5545.91

