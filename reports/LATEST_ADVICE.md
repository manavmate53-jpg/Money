# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-24 07:33:39 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 33/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `79` W+L trades (`46W / 33L / 7BE`)
- **Rolling Win Rate**: **58.2%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$87.02**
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
| **Dollar Risk ($)** | **`$1.42`** | **1.42%** of $100 equity |
| **Required Margin** | `$0.14` | Leverage 1:1000 |
| **Entry Zone** | **`2722.29 - 2734.12`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2750.68`** | 28.39 points distance |
| **Take Profit 1 (TP1)** | **`2637.12`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`2594.54`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2693.90 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.2 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [2804.46-2814.61] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 2748.99
- k-NN Analogs (k=20): 60.0% win rate, +0.18R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 2862.38; POI: H4 BULLISH_IFVG [2792.36-2834.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2853.40; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 30.70 (4-candle hold); POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [30.48-31.05] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 29.80; Pure PA: Support-to-Resistance polarity flip @ 30.93; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 1019389.07; awaiting 2-candle hold; POI: M15 BULLISH_OB [1017149.99-1019672.13] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Pure PA: Support-to-Resistance polarity flip @ 1018224.02; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 248281.76; awaiting 2-candle hold; Liquidity: BSL swept at 249167.98 (3-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247980.25; Pure PA: Support-to-Resistance polarity flip @ 248876.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9946.88 (4-candle hold); POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9974.51-9998.66] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9957.34; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2401.50 (4-candle hold); POI: H4 BULLISH_IFVG [2257.50-2287.94] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2386.06-2452.98] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2342.28; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 85925.36; POI: H4 BULLISH_IFVG [85844.60-86052.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [86115.36-86162.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85994.50; Pure PA: Support-to-Resistance polarity flip @ 86153.09; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [118744.81-120320.59] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120549.27-121074.03] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 120833.95; MACRO_INVALIDATED: BULLISH entry zone [119489.21-119576.19] reaches/falls below H4 invalidation 122389.10
- **JD50**: H1_M15_UNALIGNED: Liquidity: EQL swept at 56318.78 (4-candle hold); M15 MSS: Bearish body close shift below 57335.84; POI: H4 BULLISH_OB [56020.67-56958.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [58408.15-59377.17] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 44131.68; awaiting 2-candle hold; POI: H4 BULLISH_FVG [43082.91-43171.82] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43832.25
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 349.12; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [345.00-345.62] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [356.42-360.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 345.66; Pure PA: Support-to-Resistance polarity flip @ 352.66; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 16649.46 (2-candle hold); POI: H4 BULLISH_OB [16532.19-16627.10] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16640.45; Pure PA: Support-to-Resistance polarity flip @ 16669.90; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 5474.24 (3-candle hold); M15 MSS: Bearish body close shift below 5463.78; POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5472.79-5501.73] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.00, H4 conf=0.72); k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)

