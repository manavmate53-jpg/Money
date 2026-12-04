# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 03:43:07 UTC***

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
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.23`** | **1.23%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`3256.19 - 3267.09`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3302.51`** | 40.87 points distance |
| **Take Profit 1 (TP1)** | **`3159.46`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3098.16`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3209.87 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_OB [3447.21-3572.41] (CLEAR_DIRECT_POI)
- Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=4.36, H4 conf=0.71)
- k-NN Analogs (k=20): 65.0% win rate, +1.31R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict H4/H1 trend alignment filters before taking bullish limit pullbacks on Jump Indices to avoid premature counter-trend scaling.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [32.42-33.52] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [33.52-34.58] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [958211.43-969476.06] (NO_IDM_NEEDED)
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 231397.25 (2-candle hold); POI: H4 BULLISH_IFVG [225601.23-226264.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 230385.50; MACRO_INVALIDATED: BEARISH entry zone [232284.95-232625.12] reaches/exceeds H4 invalidation 227761.69
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9656.56 (4-candle hold); POI: M15 BULLISH_IFVG [9656.97-9663.83] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [9665.58-9666.66] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 3008.11 (2-candle hold); POI: H1 BULLISH_OB [2962.71-3002.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3015.32-3080.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3028.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [2183.07-2215.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2299.26-2406.87] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2224.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [89731.64-90039.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 89994.18; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 115693.05 (5-candle hold); POI: H1 BULLISH_IFVG [115997.04-116372.79] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [117004.88-117639.52] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 117166.23; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 75471.04 (4-candle hold); POI: H4 BULLISH_BREAKER [72109.59-75214.82] (NO_IDM_NEEDED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 41693.71 (2-candle hold); POI: H1 BULLISH_FVG [40971.61-41220.96] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41459.43; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 415.49 (3-candle hold); POI: H4 BULLISH_FVG [398.20-403.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 398.20; Pure PA: Support-to-Resistance polarity flip @ 406.61; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15743.68-15811.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 15806.94; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.50R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [5529.59-5590.89] (CLEAR_DIRECT_POI); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

