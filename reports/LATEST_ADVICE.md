# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 00:26:59 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `9` W+L trades (`3W / 6L / 7BE`)
- **Rolling Win Rate**: **33.3%**
- **Profit Factor**: **0.25** (Target: $\ge 1.50$)
- **Max Drawdown**: **4.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.63**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: EQL Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.08`** | **1.08%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`3899.52 - 3907.95`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3871.81`** | 36.14 points distance |
| **Take Profit 1 (TP1)** | **`3998.30`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`4000.06`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3944.09 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: EQL swept at 3904.68 (2-candle hold)
- POI: H4 BULLISH_IFVG [3834.36-3905.50] (NO_IDM_NEEDED)
- Inducement Warning: Unswept IDM at 3938.45 resting in front of Bearish POI
- Pure PA: Resistance-to-Support polarity flip @ 3891.97
- k-NN Analogs (k=20): 50.0% win rate, +0.75R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD75.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [35.62-35.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [36.40-36.58] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 35.19; Pure PA: Support-to-Resistance polarity flip @ 36.45
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 937875.63 (2-candle hold); M15 MSS: Bearish body close shift below 941672.02; POI: H4 BULLISH_OB [919114.79-928912.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [937975.04-938051.49] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 934300.03; Pure PA: Support-to-Resistance polarity flip @ 938953.58; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 225253.56 (3-candle hold); POI: H4 BULLISH_IFVG [224747.76-225299.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [227582.43-228080.97] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 228486.75; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 13.79 pt SL risks $2.76 (2.8%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3251.34-3278.59] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3317.45-3363.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3294.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 1958.80 (3-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1935.52; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQL swept at 89329.67 (3-candle hold); POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [89447.78-89598.87] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89229.62; Pure PA: Support-to-Resistance polarity flip @ 89396.31; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 121016.31 (2-candle hold); POI: H1 BULLISH_BREAKER [120064.99-120844.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [121029.34-121118.46] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 121016.31; Pure PA: Support-to-Resistance polarity flip @ 121118.46; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [79648.63-79822.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 43277.12 (4-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42719.43-43342.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 43001.11; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **R_100**: RISK_CAP_EXCEEDED: Risk $1.99 exceeds live advisor $1.50 (1.5%) ceiling
- **BOOM1000**: MACRO_INVALIDATED: Liquidity Watch: EQL wicked at 15814.87; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [15752.81-15816.75] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15879.87-16042.01] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [15915.17-15925.64] reaches/exceeds H4 invalidation 15821.14
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.66 exceeds live advisor $1.50 (1.5%) ceiling

