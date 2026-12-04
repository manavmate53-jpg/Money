# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 20:52:23 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 14/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `33` W+L trades (`20W / 13L / 7BE`)
- **Rolling Win Rate**: **60.6%**
- **Profit Factor**: **0.65** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.88**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.07`** | **1.07%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`3288.08 - 3300.00`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3323.84`** | 35.76 points distance |
| **Take Profit 1 (TP1)** | **`3198.68`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3176.80`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3252.32 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 3284.04 (4-candle hold)
- POI: H1 BULLISH_IFVG [3212.62-3248.29] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [3295.98-3330.80] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 3222.07
- Pure PA: Support-to-Resistance polarity flip @ 3291.35
- Candlestick Trigger: BULLISH_PIN_BAR
- k-NN Analogs (k=20): 60.0% win rate, +0.59R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require an M15 candle close confirmation past the inducement level and enforce a minimum ATR buffer of 0.75 on all Jump Index stop-loss placements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [27.46-27.78] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [27.95-29.17] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.27; MACRO_INVALIDATED: BULLISH entry zone [27.57-27.67] reaches/falls below H4 invalidation 29.23
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 973652.61 (2-candle hold); POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_FVG [971610.33-974302.79] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 968739.41; Pure PA: Support-to-Resistance polarity flip @ 974728.66; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 230625.47 (3-candle hold); POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Pure PA: Support-to-Resistance polarity flip @ 229031.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 9698.40; awaiting 2-candle hold; POI: H4 BULLISH_FVG [9690.90-9692.72] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9689.08-9702.77] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9679.90; Pure PA: Support-to-Resistance polarity flip @ 9701.50; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3127.42 (4-candle hold); POI: H4 BULLISH_FVG [3038.39-3053.41] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3122.56-3263.54] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3040.15; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.75R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2327.66 (2-candle hold); POI: H1 BULLISH_FVG [2286.51-2295.63] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2299.26-2406.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2280.67; Pure PA: Support-to-Resistance polarity flip @ 2309.52; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [90460.98-90467.11] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [90524.55-90793.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 90339.26; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 117087.05; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 117315.10; POI: H4 BULLISH_FVG [116529.27-116696.84] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 118342.25 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 117131.56
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 74391.12 (2-candle hold); POI: H4 BULLISH_BREAKER [72109.59-75214.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 73850.43; Pure PA: Support-to-Resistance polarity flip @ 74126.86; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 42406.84 (4-candle hold); POI: H4 BULLISH_IFVG [40842.10-41605.93] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 41465.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 428.44 (2-candle hold); POI: H4 BULLISH_IFVG [402.39-418.64] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [427.30-440.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 421.10; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 15955.28 (2-candle hold); POI: H4 BULLISH_FVG [15923.35-15943.71] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [15955.67-15959.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 15887.54; Pure PA: Support-to-Resistance polarity flip @ 15992.75; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 5527.97 (2-candle hold); POI: H4 BULLISH_FVG [5500.05-5516.30] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5519.61; Pure PA: Support-to-Resistance polarity flip @ 5529.59; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=30.0% < 52% or avg_r=-0.06R <= +0.15R)

