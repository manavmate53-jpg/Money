# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-01 07:23:05 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 41/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2965.67; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2965.46-2974.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2973.31; Pure PA: Support-to-Resistance polarity flip @ 2971.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [54.06-54.45] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [56.76-56.78] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56.04; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 987971.59 (4-candle hold); POI: H4 BULLISH_FVG [981252.27-987498.27] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [984122.95-985587.77] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 984356.52; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [273559.91-280624.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 280624.19

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2965.67; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2965.46-2974.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2973.31; Pure PA: Support-to-Resistance polarity flip @ 2971.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [54.06-54.45] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [56.76-56.78] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56.04; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 987971.59 (4-candle hold); POI: H4 BULLISH_FVG [981252.27-987498.27] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [984122.95-985587.77] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 984356.52; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [273559.91-280624.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 280624.19
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9730.36 (3-candle hold); POI: M15 BULLISH_OB [9728.07-9738.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9744.67; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2632.92 (3-candle hold); POI: H1 BULLISH_BREAKER [2618.07-2669.60] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2665.55-2683.82] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2656.88; Pure PA: Support-to-Resistance polarity flip @ 2662.18; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2589.34 (3-candle hold); POI: H4 BULLISH_OB [2481.28-2577.79] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 2644.19 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2577.79; Pure PA: Support-to-Resistance polarity flip @ 2606.64; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDH swept at 85865.41 (4-candle hold); POI: H4 BULLISH_IFVG [85767.15-85789.36] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [85929.17-86149.54] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85680.88; Pure PA: Support-to-Resistance polarity flip @ 85876.59; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [118372.43-118607.73] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [118607.73-119918.59] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 118952.21; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.77R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 58318.56 resting in front of Bullish POI; POI: M15 BEARISH_OB [64489.52-64747.38] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 64474.71; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 40502.12 (5-candle hold); POI: H1 BULLISH_FVG [41330.61-41466.85] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [41259.46-41916.92] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 41917.92; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [300.36-305.57] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [307.10-311.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 308.41; Pure PA: Support-to-Resistance polarity flip @ 309.18; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 15981.17 (4-candle hold); POI: H4 BULLISH_OB [15791.88-15916.44] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16006.90-16013.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15949.75; Pure PA: Support-to-Resistance polarity flip @ 15989.56; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 5449.92; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [5414.82-5453.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5489.21-5493.68] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5458.00; Pure PA: Support-to-Resistance polarity flip @ 5449.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

