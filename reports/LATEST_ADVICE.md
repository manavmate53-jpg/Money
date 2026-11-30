# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 16:18:03 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `14` W+L trades (`6W / 8L / 7BE`)
- **Rolling Win Rate**: **42.9%**
- **Profit Factor**: **0.34** (Target: $\ge 1.50$)
- **Max Drawdown**: **5.2%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.96**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: SSL Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.01 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.86`** | **0.86%** of $100 equity |
| **Required Margin** | `$0.04` | Leverage 1:1000 |
| **Entry Zone** | **`3786.52 - 3795.74`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3733.57`** | 57.56 points distance |
| **Take Profit 1 (TP1)** | **`3935.03`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3997.39`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3857.91 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.8 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: SSL swept at 3752.01 (4-candle hold)
- M15 MSS: Bullish body close shift above 3748.15
- POI: H1 BULLISH_OB [3687.89-3796.54] (IDM_SWEPT_CONFIRMED)
- POI: H4 BEARISH_OB [3889.73-3997.39] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 3800.12
- Pure PA: Support-to-Resistance polarity flip @ 3802.25
- Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=4.12, H4 conf=0.70)
- k-NN Analogs (k=20): 55.0% win rate, +0.93R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 35.35 (4-candle hold); POI: H1 BULLISH_FVG [34.58-35.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [36.35-36.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 34.92; Pure PA: Support-to-Resistance polarity flip @ 35.60; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 950006.48 (3-candle hold); POI: H4 BULLISH_FVG [943731.50-944751.26] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [947478.42-948361.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 945964.61; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 233137.82 (3-candle hold); POI: H4 BULLISH_IFVG [230959.97-231809.32] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [231809.32-233259.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Pure PA: Support-to-Resistance polarity flip @ 231809.32; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 9721.87 (4-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9738.59; Pure PA: Support-to-Resistance polarity flip @ 9758.04; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [3228.68-3293.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3196.79
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1980.07 (2-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1964.01-2018.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1951.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 88835.05 (5-candle hold); POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89075.92-89376.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89139.55; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [120064.99-120844.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [120414.98-120491.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 120603.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 856.41 pt SL (x1.50 Jump gap buffer=1284.62 pt) risks $12.85 (12.8%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [42690.30-42828.38] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42690.30; Pure PA: Support-to-Resistance polarity flip @ 43001.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [352.03-352.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 353.87; Pure PA: Support-to-Resistance polarity flip @ 356.86; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 15814.87 (2-candle hold); Liquidity Watch: BSL wicked at 15827.60; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [15752.81-15816.75] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15879.87-16042.01] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 15810.37; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=15.0% < 42% or avg_r=-0.47R <= +0.15R)
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.56 exceeds live advisor $1.50 (1.5%) ceiling

