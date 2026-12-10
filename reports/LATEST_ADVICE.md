# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-10 09:42:49 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 19/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `54` W+L trades (`31W / 23L / 7BE`)
- **Rolling Win Rate**: **57.4%**
- **Profit Factor**: **0.52** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.66**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.31`** | **1.31%** of $100 equity |
| **Required Margin** | `$0.13` | Leverage 1:1000 |
| **Entry Zone** | **`2575.14 - 2581.25`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2601.33`** | 26.19 points distance |
| **Take Profit 1 (TP1)** | **`2509.66`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2470.38`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2548.95 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_OB [2623.41-2692.43] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 55.0% win rate, +0.93R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory M15 candle close confirmation and a minimum of 3 sweep candles prior to entering limit pullbacks on Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: SSL swept at 3268.25 (3-candle hold); Liquidity: P4HH swept at 3287.98 (4-candle hold); POI: H4 BULLISH_OB [3094.84-3212.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3286.73-3357.81] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3246.41; Pure PA: Support-to-Resistance polarity flip @ 3264.48; MACRO_INVALIDATED: BEARISH entry zone [3298.53-3310.47] reaches/exceeds H4 invalidation 3082.58
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.40; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 997501.90; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [995026.85-999428.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1000893.00-1006450.19] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1001312.48
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 239008.62 (3-candle hold); POI: M15 BULLISH_OB [239000.60-239999.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [239463.25-239664.39] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 240318.95; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [9760.55-9790.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [9800.47-9816.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9791.09; Pure PA: Support-to-Resistance polarity flip @ 9790.09
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2540.54; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2328.00-2442.16] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2537.84-2546.87] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 88631.13; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [88527.59-88675.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88617.55; Pure PA: Support-to-Resistance polarity flip @ 88542.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: MACRO_INVALIDATED: Liquidity: P4HL swept at 119777.75 (4-candle hold); POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (NO_IDM_NEEDED); MACRO_INVALIDATED: BULLISH entry zone [119765.92-119887.47] reaches/falls below H4 invalidation 119777.75
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 69623.96 (5-candle hold); POI: H1 BULLISH_IFVG [67794.93-68175.12] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 67868.73; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 42888.27 (3-candle hold); POI: M15 BULLISH_OB [42341.98-42479.70] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42937.13-43893.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42746.16; Pure PA: Support-to-Resistance polarity flip @ 42519.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [490.95-497.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [495.15-507.96] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 491.78; Pure PA: Support-to-Resistance polarity flip @ 499.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 16281.47; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [16233.39-16252.48] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16281.72
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 5519.50; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [5520.72-5572.51] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5518.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

