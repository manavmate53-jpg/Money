# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 14:48:04 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `21` W+L trades (`10W / 11L / 7BE`)
- **Rolling Win Rate**: **47.6%**
- **Profit Factor**: **0.33** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.88**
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
| **Recommended Lot Size** | **`2.0 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`30.81 - 30.93`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`31.31`** | 0.50 points distance |
| **Take Profit 1 (TP1)** | **`29.56`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`28.81`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`30.31 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.4 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_OB [32.42-33.52] (CLEAR_DIRECT_POI)
- Candlestick Trigger: BEARISH_ENGULFING
- k-NN Analogs (k=20): 60.0% win rate, +0.99R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 3776.75 (4-candle hold); POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3807.09; Pure PA: Support-to-Resistance polarity flip @ 3789.79; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.10R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 963125.10 (2-candle hold); POI: H1 BULLISH_BREAKER [959652.15-962934.45] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [963373.73-964369.40] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 963125.10; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 235778.27 (3-candle hold); POI: H4 BULLISH_FVG [234640.33-234758.06] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [235845.86-236898.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 235209.83; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [9712.27-9713.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9723.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2978.20 (4-candle hold); POI: M15 BULLISH_BREAKER [2997.14-3012.37] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3043.54-3056.68] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3056.68; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2034.30 (2-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1982.32; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [89192.77-89331.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89395.73; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 119564.36 (3-candle hold); POI: H4 BEARISH_OB [119564.36-122852.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 119746.57; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [73219.14-73658.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [73871.31-75249.73] (NO_IDM_NEEDED); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 42094.42 (5-candle hold); POI: M15 BULLISH_FVG [42595.92-42680.06] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [42527.79-42775.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42753.80; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 362.31 (3-candle hold); M15 MSS: Bullish body close shift above 353.74; POI: H1 BULLISH_IFVG [356.75-359.43] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [364.32-370.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 356.88; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [15629.91-15638.31] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [15660.82-15668.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 15645.93; Pure PA: Support-to-Resistance polarity flip @ 15702.81; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5577.47-5594.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5609.08; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)

