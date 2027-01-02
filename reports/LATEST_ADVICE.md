# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-02 00:53:17 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 42/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `83` W+L trades (`49W / 34L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.70** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.72**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`STANDBY`** *(0/15 instruments passed all $100 execution gates)*
- **Directional Bias**: **NEUTRAL_NO_TRADE**
- **Market Regime**: `STANDBY_NO_ACTIONABLE_SETUP`
- **Primary Strategy**: `NONE`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.0 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.00`** | **0.0%** of $100 equity |
| **Required Margin** | `$0.00` | Leverage 1:1000 |
| **Entry Zone** | **`STANDBY (0/15 Actionable Setups)`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`N/A (Standby)`** | 0.00 points distance |
| **Take Profit 1 (TP1)** | **`N/A (Standby)`** | Planned R:R: **N/A (No Active Setup)** |
| **Take Profit 2 (TP2)** | **`N/A (Standby)`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`N/A (Standby)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **N/A (Awaiting Valid Entry)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- STEPINDEX: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- JD75: MACRO_INVALIDATED: Liquidity: P4HL swept at 2907.39 (4-candle hold); POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2939.25-2981.11] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2873.05; Pure PA: Support-to-Resistance polarity flip @ 2953.77; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH SL 2868.43 sits beyond H4 invalidation 2888.60
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 57.46 (3-candle hold); Inducement Warning: Unswept IDM at 38.4 resting in front of Bullish POI; POI: H1 BEARISH_OB [56.42-57.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56.04; Pure PA: Support-to-Resistance polarity flip @ 56.69; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: MACRO_INVALIDATED: Liquidity Watch: P4HH wicked at 1009595.71; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [997944.23-1008136.25] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [1014270.74-1014983.78] reaches/exceeds H4 invalidation 978001.16
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: BSL swept at 285215.10 (4-candle hold); POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 282736.13; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: P4HL swept at 2907.39 (4-candle hold); POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2939.25-2981.11] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2873.05; Pure PA: Support-to-Resistance polarity flip @ 2953.77; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH SL 2868.43 sits beyond H4 invalidation 2888.60
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 57.46 (3-candle hold); Inducement Warning: Unswept IDM at 38.4 resting in front of Bullish POI; POI: H1 BEARISH_OB [56.42-57.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56.04; Pure PA: Support-to-Resistance polarity flip @ 56.69; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: MACRO_INVALIDATED: Liquidity Watch: P4HH wicked at 1009595.71; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [997944.23-1008136.25] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [1014270.74-1014983.78] reaches/exceeds H4 invalidation 978001.16
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 285215.10 (4-candle hold); POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 282736.13; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9761.31 (2-candle hold); POI: H4 BULLISH_IFVG [9748.67-9751.53] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9756.58; Pure PA: Support-to-Resistance polarity flip @ 9758.49; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2682.82; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [2597.79-2640.07] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2658.22-2679.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2656.88; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2617.79-2640.33] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2585.21
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [85680.88-85712.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85661.67; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: MACRO_INVALIDATED: Liquidity: SSL swept at 114920.30 (2-candle hold); POI: H4 BEARISH_FVG [115395.29-115990.42] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 115338.29; MACRO_INVALIDATED: BULLISH entry zone [114864.47-114974.08] reaches/falls below H4 invalidation 117383.59
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 67050.40 (3-candle hold); POI: H4 BULLISH_IFVG [64906.88-66065.92] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [66875.91-67247.60] (CLEAR_DIRECT_POI); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 41917.42 (4-candle hold); Liquidity Watch: BSL wicked at 42371.64; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [41471.52-41977.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [42279.73-43759.91] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41970.06; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 312.01 (4-candle hold); POI: H4 BULLISH_IFVG [307.91-309.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [316.11-320.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 309.57; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15791.88-15916.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [15949.75-16013.15] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 15929.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [5409.60-5435.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5402.60; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)

