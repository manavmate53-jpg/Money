# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-02 01:13:15 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2907.39; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2939.25-2981.11] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2873.05; Pure PA: Support-to-Resistance polarity flip @ 2953.77; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 57.46 (4-candle hold); Inducement Warning: Unswept IDM at 38.4 resting in front of Bullish POI; POI: H1 BEARISH_OB [56.42-57.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56.04; Pure PA: Support-to-Resistance polarity flip @ 56.69; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: MACRO_INVALIDATED: Liquidity: P4HH swept at 1009595.71 (2-candle hold); POI: H4 BULLISH_FVG [997944.23-1007312.09] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [1014267.66-1014986.86] reaches/exceeds H4 invalidation 978001.16
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1781.22 pt SL risks $8.91 (8.9%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2907.39; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2939.25-2981.11] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2873.05; Pure PA: Support-to-Resistance polarity flip @ 2953.77; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 57.46 (4-candle hold); Inducement Warning: Unswept IDM at 38.4 resting in front of Bullish POI; POI: H1 BEARISH_OB [56.42-57.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56.04; Pure PA: Support-to-Resistance polarity flip @ 56.69; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 1009595.71 (2-candle hold); POI: H4 BULLISH_FVG [997944.23-1007312.09] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [1014267.66-1014986.86] reaches/exceeds H4 invalidation 978001.16
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1781.22 pt SL risks $8.91 (8.9%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9761.31 (3-candle hold); POI: H4 BULLISH_IFVG [9748.67-9751.53] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9748.67; Pure PA: Support-to-Resistance polarity flip @ 9750.27; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2682.82 (3-candle hold); POI: H1 BULLISH_OB [2597.79-2640.07] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [2648.47-2653.79] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2645.07; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2617.79-2640.33] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2585.21
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 85611.76; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [85680.88-85712.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85606.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 485.42 pt SL (x1.50 Jump gap buffer=728.13 pt) risks $7.28 (7.3%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 66287.39; awaiting 2-candle hold; Liquidity: PDH swept at 67050.40 (4-candle hold); POI: H4 BULLISH_IFVG [64906.88-66065.92] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [66287.39-67679.24] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: MACRO_INVALIDATED: Liquidity: P4HH swept at 42231.25 (2-candle hold); POI: H4 BULLISH_IFVG [41471.52-41977.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [42279.73-43759.91] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41970.06; Pure PA: Support-to-Resistance polarity flip @ 41917.92; MACRO_INVALIDATED: BEARISH entry zone [42605.54-42694.00] reaches/exceeds H4 invalidation 42371.64
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 312.01 (4-candle hold); POI: H4 BULLISH_IFVG [307.91-309.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [316.11-320.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 309.57; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15791.88-15916.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [15949.75-16013.15] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 15929.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5383.75 (4-candle hold); POI: M15 BULLISH_FVG [5388.94-5390.22] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5409.60-5435.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5402.60; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

