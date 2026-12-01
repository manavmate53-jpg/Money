# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 05:33:06 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `20` W+L trades (`9W / 11L / 7BE`)
- **Rolling Win Rate**: **45.0%**
- **Profit Factor**: **0.31** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.72**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.41`** | **1.41%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`3000.64 - 3007.23`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3028.89`** | 28.25 points distance |
| **Take Profit 1 (TP1)** | **`2930.01`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2887.64`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2972.39 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [3082.90-3093.53] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 50.0% win rate, +0.85R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 3855.86 (2-candle hold); POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [3802.25-3883.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3807.09; Pure PA: Support-to-Resistance polarity flip @ 3889.73; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 32.62 (5-candle hold); POI: H1 BULLISH_IFVG [33.22-33.46] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [34.86-36.02] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 962256.10 (3-candle hold); POI: H4 BULLISH_FVG [953658.21-959253.13] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [960095.27-961301.48] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 233137.82; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [230959.97-231809.32] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [234775.63-234990.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 231347.76
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9702.81 (4-candle hold); POI: M15 BULLISH_IFVG [9702.86-9704.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9722.62-9738.86] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9711.02; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2032.29 (5-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1964.01-2018.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1951.47; Pure PA: Support-to-Resistance polarity flip @ 1987.95; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 260.07 pt SL (x1.50 Jump gap buffer=390.11 pt) risks $3.90 (3.9%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [122175.66-122658.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [122658.22-123823.79] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 121701.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 580.71 pt SL (x1.50 Jump gap buffer=871.06 pt) risks $8.71 (8.7%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 42517.65; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 355.86 (4-candle hold); POI: H1 BULLISH_FVG [351.95-353.53] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [359.43-365.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 353.87; Pure PA: Support-to-Resistance polarity flip @ 356.86; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15791.38; Pure PA: Support-to-Resistance polarity flip @ 15812.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [5600.36-5614.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)

