# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 11:42:27 UTC***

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
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *Emir Gams: Strict Bearish One-Time Framing (LL+LH+LC)*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`1.85 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`31.07 - 31.21`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`31.61`** | 0.54 points distance |
| **Take Profit 1 (TP1)** | **`29.72`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`28.91`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`30.53 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- M15 MSS: Bearish body close shift below 32.98
- POI: H4 BEARISH_OB [32.42-33.52] (NO_IDM_NEEDED)
- Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- k-NN Analogs (k=20): 75.0% win rate, +1.62R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3889.37 (5-candle hold); POI: H1 BULLISH_IFVG [3727.58-3738.59] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3775.07-3788.29] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3789.79; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3123.02 pt SL risks $15.62 (15.6%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 224762.01 resting in front of Bullish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 236711.95
- **1HZ10V**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [9718.25-9722.13] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9722.62; Pure PA: Support-to-Resistance polarity flip @ 9737.88
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2984.91 (3-candle hold); POI: M15 BULLISH_OB [2984.24-2998.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3043.54-3056.68] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 30.64 pt SL risks $6.13 (6.1%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 89361.57; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [89192.77-89331.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89245.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [119923.31-120856.15] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 120396.85; Pure PA: Support-to-Resistance polarity flip @ 121091.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [73871.31-75249.73] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 80376.08 resting in front of Bearish POI
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42175.87 (4-candle hold); POI: M15 BULLISH_IFVG [42194.20-42206.11] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 45922.3486 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 42526.52; Pure PA: Support-to-Resistance polarity flip @ 42517.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [351.62-352.25] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [351.95-353.53] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 353.87; Pure PA: Support-to-Resistance polarity flip @ 356.86; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 15765.69; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 15645.93; Pure PA: Support-to-Resistance polarity flip @ 15734.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 5609.08; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5577.47-5594.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Pure PA: Support-to-Resistance polarity flip @ 5609.08; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)

