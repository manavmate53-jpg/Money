# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 00:27:25 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 11/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `22` W+L trades (`11W / 11L / 7BE`)
- **Rolling Win Rate**: **50.0%**
- **Profit Factor**: **0.34** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.99**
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
| **Recommended Lot Size** | **`2.04 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`30.70 - 30.82`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`31.19`** | 0.49 points distance |
| **Take Profit 1 (TP1)** | **`29.47`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`28.74`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`30.21 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: SSL wicked at 30.27; awaiting 2-candle hold
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_OB [29.93-30.39] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_OB [32.42-33.52] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 30.19
- k-NN Analogs (k=20): 55.0% win rate, +0.84R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 3872.81 (4-candle hold); M15 MSS: Bullish body close shift above 3798.45; POI: H1 BULLISH_IFVG [3825.23-3863.50] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3863.89; Pure PA: Support-to-Resistance polarity flip @ 3889.73; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 964770.95; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [960951.07-963153.66] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [965544.46-967972.52] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 966576.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [230959.97-231809.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [231572.98-232026.31] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Pure PA: Support-to-Resistance polarity flip @ 232172.11; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9689.63 (4-candle hold); POI: M15 BULLISH_FVG [9694.77-9698.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [9697.92-9720.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9701.21; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2969.55-3026.44] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [3087.93-3094.56] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3043.54; Pure PA: Support-to-Resistance polarity flip @ 3093.53; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2076.32 (3-candle hold); POI: H4 BULLISH_BREAKER [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2038.96; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: RISK_CAP_EXCEEDED: Risk $1.97 exceeds live advisor $1.50 (1.5%) ceiling
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 487.35 pt SL (x1.50 Jump gap buffer=731.02 pt) risks $7.31 (7.3%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 72748.94; POI: H4 BEARISH_IFVG [73352.80-73553.06] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42175.87 (3-candle hold); POI: H1 BEARISH_OB [42443.78-42886.96] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42443.78
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 4.82 pt SL risks $2.41 (2.4%), exceeding $2.00 hard cap.
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: SSL swept at 15714.48 (3-candle hold); Liquidity: P4HH swept at 15745.11 (2-candle hold); POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15736.13; Pure PA: Support-to-Resistance polarity flip @ 15752.54; MACRO_INVALIDATED: BULLISH entry zone [15725.75-15734.16] reaches/falls below H4 invalidation 15846.71
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [5571.18-5583.20] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5583.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

