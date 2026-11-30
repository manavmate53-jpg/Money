# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 00:57:05 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `10` W+L trades (`4W / 6L / 7BE`)
- **Rolling Win Rate**: **40.0%**
- **Profit Factor**: **0.32** (Target: $\ge 1.50$)
- **Max Drawdown**: **4.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.03**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.09`** | **1.09%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`3923.14 - 3931.58`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3895.41`** | 36.17 points distance |
| **Take Profit 1 (TP1)** | **`4022.01`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`4076.26`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3967.75 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.4 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: EQL swept at 3904.68 (4-candle hold)
- Liquidity: P4HH swept at 3938.45 (2-candle hold)
- POI: H4 BULLISH_IFVG [3834.36-3905.50] (NO_IDM_NEEDED)
- Pure PA: Resistance-to-Support polarity flip @ 3891.97
- k-NN Analogs (k=20): 50.0% win rate, +0.75R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Reinforce SMC_ICT weighting on 1HZ75V during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 36.35 (2-candle hold); POI: H1 BULLISH_IFVG [35.62-35.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [36.40-36.58] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 35.47; Pure PA: Support-to-Resistance polarity flip @ 36.65; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 937875.63 (4-candle hold); M15 MSS: Bearish body close shift below 941672.02; POI: H4 BULLISH_OB [919114.79-928912.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [937975.04-938051.49] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 934300.03; Pure PA: Support-to-Resistance polarity flip @ 938953.58; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 225253.56 (3-candle hold); POI: H4 BULLISH_IFVG [224747.76-225299.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [227582.43-228080.97] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 228486.75; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9737.07 (2-candle hold); POI: H4 BULLISH_IFVG [9727.05-9733.93] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (CLEAR_DIRECT_POI); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3251.34-3278.59] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3317.45-3363.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3294.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 1958.80 (2-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1935.52; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 89361.57; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [89447.78-89598.87] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89229.62; Pure PA: Support-to-Resistance polarity flip @ 89396.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 121016.31 (4-candle hold); POI: H1 BULLISH_IFVG [120317.88-120747.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [121039.46-121118.46] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 120877.78; Pure PA: Support-to-Resistance polarity flip @ 121118.46; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [79648.63-80088.58] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 80569.04; Pure PA: Support-to-Resistance polarity flip @ 81176.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 42844.10; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42719.43-43342.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 43001.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 353.59 (5-candle hold); M15 MSS: Bullish body close shift above 357.29; POI: H1 BULLISH_IFVG [357.90-359.44] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [378.64-379.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 370.64; MACRO_INVALIDATED: BULLISH entry zone [363.64-364.64] reaches/falls below H4 invalidation 373.38
- **BOOM1000**: MACRO_INVALIDATED: Liquidity Watch: EQL wicked at 15814.87; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [15752.81-15816.75] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BEARISH SL 15851.55 sits beyond H4 invalidation 15821.14
- **CRASH1000**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 5607.05; POI: H1 BULLISH_BREAKER [5600.36-5614.08] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5627.82-5644.09] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5610.35; Pure PA: Support-to-Resistance polarity flip @ 5623.48; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

