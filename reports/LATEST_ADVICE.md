# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 16:06:50 UTC***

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
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: H1_SSL Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.01 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.00`** | **1.0%** of $100 equity |
| **Required Margin** | `$0.04` | Leverage 1:1000 |
| **Entry Zone** | **`3818.07 - 3827.43`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3760.60`** | 66.83 points distance |
| **Take Profit 1 (TP1)** | **`3994.50`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3997.39`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3894.26 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.6 hours (3 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: H1_SSL swept at 3733.35 (4-candle hold)
- POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 3850.36
- Pure PA: Support-to-Resistance polarity flip @ 3889.73
- k-NN Analogs (k=20): 55.0% win rate, +0.81R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 30.42 (5-candle hold); POI: H4 BEARISH_OB [32.42-33.52] (CLEAR_DIRECT_POI); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3258.06 pt SL risks $16.29 (16.3%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 238118.71 (5-candle hold); POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [235845.86-236898.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 235209.83; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [9712.27-9713.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9723.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [2973.70-2978.20] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2978.20; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=6.59, H4 conf=0.70); k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2033.30 (3-candle hold); POI: H4 BULLISH_BREAKER [1935.52-2028.89] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [2025.86-2028.15] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2017.92; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQL swept at 89361.57 (3-candle hold); POI: H4 BULLISH_IFVG [89192.77-89331.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89395.73; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 119564.36 (4-candle hold); POI: H4 BEARISH_OB [119564.36-122852.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120065.38; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 537.60 pt SL (x1.50 Jump gap buffer=806.40 pt) risks $8.06 (8.1%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [42541.78-42631.64] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 45922.3486 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 42753.80
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 363.61; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [356.88-360.82] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [364.32-370.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 356.88; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 32.65 pt SL risks $6.53 (6.5%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5594.32 (2-candle hold); POI: H1 BULLISH_IFVG [5577.47-5594.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5609.08; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

