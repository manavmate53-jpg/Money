# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 14:12:27 UTC***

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
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HL Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.32`** | **1.32%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`3756.32 - 3765.54`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3721.62`** | 43.92 points distance |
| **Take Profit 1 (TP1)** | **`3875.34`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3876.98`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3809.46 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HL swept at 3733.35 (2-candle hold)
- POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED)
- Pure PA: Support-to-Resistance polarity flip @ 3789.79
- Candlestick Trigger: BULLISH_ENGULFING
- k-NN Analogs (k=20): 65.0% win rate, +1.16R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3023.90 pt SL risks $15.12 (15.1%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 236711.95 (3-candle hold); POI: H4 BULLISH_FVG [234640.33-234758.06] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [235845.86-236898.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 235209.83; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [9712.27-9713.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9711.02; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2978.20 (3-candle hold); POI: M15 BULLISH_IFVG [2981.01-2983.64] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3043.54-3056.68] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2984.91; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2033.30 (4-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1982.32; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQL swept at 89361.57 (3-candle hold); POI: H4 BULLISH_IFVG [89192.77-89331.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89395.73; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 119564.36 (2-candle hold); POI: H4 BEARISH_OB [119564.36-122852.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 119746.57; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [73219.14-73658.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [73352.80-73553.06] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=153.46, H4 conf=0.83); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 42094.42 (5-candle hold); POI: M15 BULLISH_IFVG [42194.20-42206.11] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [42527.79-42775.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42236.94; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 353.74; POI: H1 BULLISH_IFVG [356.75-359.43] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [359.43-365.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 356.88; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 15675.55; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [15680.91-15752.54] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 15645.93; Pure PA: Support-to-Resistance polarity flip @ 15714.48; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5577.47-5594.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5609.08; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)

