# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 13:12:56 UTC***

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
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.24`** | **1.24%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`4078.50 - 4088.11`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`4046.91`** | 41.20 points distance |
| **Take Profit 1 (TP1)** | **`4191.11`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`4252.91`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`4129.31 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.4 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bullish HH/HL structure progression
- POI: H4 BULLISH_OB [3814.12-3913.36] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_OB [4200.12-4324.07] (IDM_SWEPT_CONFIRMED)
- k-NN Analogs (k=20): 60.0% win rate, +1.10R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce minimum hold time before break-even activation on Jump Indices to prevent premature stopouts on minor retracements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: POI: M15 BULLISH_FVG [28.94-29.03] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [29.56-29.89] (CLEAR_DIRECT_POI)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 957072.49 (3-candle hold); POI: H1 BULLISH_IFVG [958978.95-959044.13] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [960951.07-963153.66] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 963153.66; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.30R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 227762.49 (4-candle hold); POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231347.76-231423.43] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 229467.18; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9752.77-9759.64] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [9756.12-9760.35] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9742.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3154.29-3155.31] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3228.68-3293.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3169.18; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2088.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [89375.09-89844.08] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [90073.61-90127.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 89844.08
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [117778.25-117794.42] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [118399.26-118838.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 118551.14; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 75214.82 (4-candle hold); POI: H4 BULLISH_IFVG [73730.08-74702.37] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [73871.31-75249.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 74195.99; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [41756.20-43016.63] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41387.47; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [364.32-370.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [378.64-379.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 364.17; Pure PA: Support-to-Resistance polarity flip @ 371.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [15957.02-15989.52] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5551.72-5561.63] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [5570.57-5579.07] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

