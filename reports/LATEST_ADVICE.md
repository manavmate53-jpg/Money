# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-23 23:27:25 UTC***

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
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *Emir Gams: Strict Bullish One-Time Framing (HH+HL+HC)*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`1.96 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`30.43 - 30.60`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`30.09`** | 0.51 points distance |
| **Take Profit 1 (TP1)** | **`32.13`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`32.90`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`31.11 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.3 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bullish HH/HL structure progression
- POI: H4 BULLISH_OB [27.99-28.88] (NO_IDM_NEEDED)
- Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- k-NN Analogs (k=20): 60.0% win rate, +0.18R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2756.54; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 2778.94; POI: M15 BULLISH_OB [2730.59-2746.79] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2785.63-2834.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2834.80; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1021745.20 (4-candle hold); POI: H4 BULLISH_IFVG [1019607.27-1019819.81] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1023131.12; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 251686.29 (2-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 249856.78; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 9973.77; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9948.88-9970.26] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9974.51-9998.66] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9974.51; Pure PA: Support-to-Resistance polarity flip @ 9976.50; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [2804.46-2814.61] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.12R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2257.50-2287.94] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2386.06-2452.98] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2342.28
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 86056.21; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [85844.60-86052.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [86115.36-86162.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 86152.45; Pure PA: Support-to-Resistance polarity flip @ 86153.09; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 122641.18; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [123133.40-123193.24] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 123431.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 58609.57; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [58070.19-58836.99] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [59106.27-60003.67] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 59225.96; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: MACRO_INVALIDATED: Liquidity: SSL swept at 43309.07 (4-candle hold); POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43470.30-43854.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 43082.91; Pure PA: Support-to-Resistance polarity flip @ 43531.98; MACRO_INVALIDATED: BULLISH SL 42964.40 sits beyond H4 invalidation 43203.02
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 334.64; awaiting 2-candle hold; POI: H4 BEARISH_FVG [356.42-360.64] (CLEAR_DIRECT_POI)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [16640.45-16774.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16640.45; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5465.96 (4-candle hold); POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5472.79-5501.73] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

