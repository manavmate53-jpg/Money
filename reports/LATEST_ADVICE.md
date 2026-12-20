# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-20 15:18:09 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 29/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `75` W+L trades (`45W / 30L / 7BE`)
- **Rolling Win Rate**: **60.0%**
- **Profit Factor**: **0.61** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.16**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.29`** | **1.29%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`2997.28 - 3005.88`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3023.10`** | 25.82 points distance |
| **Take Profit 1 (TP1)** | **`2919.82`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`2915.72`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2971.46 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.8 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 2992.53 (3-candle hold)
- POI: H1 BULLISH_FVG [2967.29-2979.90] (NO_IDM_NEEDED)
- POI: H4 BEARISH_OB [3057.36-3117.35] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 2967.86
- Pure PA: Support-to-Resistance polarity flip @ 3002.54
- Candlestick Trigger: BEARISH_PIN_BAR
- k-NN Analogs (k=20): 60.0% win rate, +0.29R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Refine the profit-lock trigger threshold to allow a minimum of 0.5R excursion before engaging break-even ratcheting to prevent premature truncation of winning trades.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [3023.07-3030.66] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2998.12; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 28.40 (3-candle hold); POI: H1 BULLISH_IFVG [27.90-27.93] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.97; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: EQH swept at 1025295.17 (4-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [1030679.51-1036337.56] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1024077.07; MACRO_INVALIDATED: BEARISH SL 1026297.06 sits beyond H4 invalidation 1024077.07
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 252480.72; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 252841.89; POI: H4 BULLISH_IFVG [247511.95-251268.72] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [257777.62-263272.57] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 253456.49; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9998.43 (4-candle hold); M15 MSS: Bearish body close shift below 9984.01; POI: H4 BULLISH_OB [9907.56-9939.17] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9981.53-9984.01] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9960.76; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2027.81-2110.10] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2104.06-2192.08] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 2152.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDH swept at 85497.75 (3-candle hold); POI: H4 BULLISH_IFVG [85247.97-85421.06] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85399.99; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 122707.70 (2-candle hold); Liquidity: P4HH swept at 123028.22 (4-candle hold); POI: H4 BULLISH_IFVG [121724.31-121982.46] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [123159.80-123559.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 122574.81; Pure PA: Support-to-Resistance polarity flip @ 122707.70; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 57047.94 (5-candle hold); POI: H4 BULLISH_FVG [55754.38-56030.16] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [56737.77-57047.94] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 56567.57; Pure PA: Support-to-Resistance polarity flip @ 56661.78; MACRO_INVALIDATED: BEARISH SL 57212.72 sits beyond H4 invalidation 56961.37
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [41135.95-41817.70] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43048.93-43216.43] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_FVG [418.81-428.09] (NO_IDM_NEEDED)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 16174.49 (2-candle hold); M15 MSS: Bearish body close shift below 16198.85; POI: H4 BULLISH_BREAKER [16104.75-16181.64] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [16182.61-16189.61] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 16164.45; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5644.85-5659.55] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5641.81

