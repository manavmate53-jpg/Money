# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 00:17:40 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 13/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `29` W+L trades (`18W / 11L / 7BE`)
- **Rolling Win Rate**: **62.1%**
- **Profit Factor**: **0.65** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.30**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *Emir Gams: Strict Bearish One-Time Framing (LL+LH+LC)*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.15`** | **1.15%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`3312.15 - 3322.37`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3355.62`** | 38.36 points distance |
| **Take Profit 1 (TP1)** | **`3221.36`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3163.82`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3268.68 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_OB [3447.21-3572.41] (CLEAR_DIRECT_POI)
- Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- Pure PA: Support-to-Resistance polarity flip @ 3337.63
- Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=2.92, H4 conf=0.71)
- k-NN Analogs (k=20): 75.0% win rate, +1.61R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict H4/H1 trend alignment filters before taking bullish limit pullbacks on Jump Indices to avoid premature counter-trend scaling.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 31.35 (2-candle hold); POI: H4 BULLISH_FVG [30.33-31.15] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [32.42-33.52] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 962456.05 (4-candle hold); POI: H1 BEARISH_IFVG [966917.69-970470.94] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 967726.80; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 226292.45 (2-candle hold); POI: H4 BULLISH_IFVG [225601.23-226264.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 229031.94; MACRO_INVALIDATED: BULLISH entry zone [225939.79-226257.80] reaches/falls below H4 invalidation 227761.69
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [9656.97-9678.95] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [2962.71-3002.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3015.32-3080.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3028.47; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2258.64-2299.26] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2345.78-2371.94] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 89925.04 (3-candle hold); POI: H4 BULLISH_FVG [89602.66-89750.15] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [89808.00-89904.46] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 89825.16; Pure PA: Support-to-Resistance polarity flip @ 89805.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [115759.13-115780.38] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [115935.07-117639.52] (NO_IDM_NEEDED); MACRO_INVALIDATED: BULLISH entry zone [115723.92-115815.60] reaches/falls below H4 invalidation 118152.91
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 74068.87; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 73850.43; POI: M15 BULLISH_BREAKER [73658.65-74053.35] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 73583.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 40929.72 (2-candle hold); POI: H4 BULLISH_FVG [40840.20-40843.05] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [41044.34-42094.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40842.10; Pure PA: Support-to-Resistance polarity flip @ 41387.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [415.08-416.34] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [440.67-452.29] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 415.08; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.21, H4 conf=0.84); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15743.68-15811.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 15863.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 5528.74 (3-candle hold); POI: H1 BULLISH_IFVG [5527.15-5527.97] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5529.59; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

