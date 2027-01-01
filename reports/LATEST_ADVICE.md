# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-01 01:13:28 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2965.67; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2965.46-2974.18] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 55.92 (3-candle hold); POI: H4 BULLISH_IFVG [54.06-54.45] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [55.86-56.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 53.97; Pure PA: Support-to-Resistance polarity flip @ 55.67; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 983591.61; awaiting 2-candle hold; Liquidity: PDH swept at 986694.96 (4-candle hold); POI: H4 BULLISH_FVG [981252.27-987498.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [984356.52-988836.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 984356.52; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [270336.84-272630.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [275237.45-280259.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 272513.13; Pure PA: Support-to-Resistance polarity flip @ 274018.57; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2965.67; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2965.46-2974.18] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 55.92 (3-candle hold); POI: H4 BULLISH_IFVG [54.06-54.45] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [55.86-56.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 53.97; Pure PA: Support-to-Resistance polarity flip @ 55.67; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 983591.61; awaiting 2-candle hold; Liquidity: PDH swept at 986694.96 (4-candle hold); POI: H4 BULLISH_FVG [981252.27-987498.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [984356.52-988836.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 984356.52; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [270336.84-272630.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [275237.45-280259.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 272513.13; Pure PA: Support-to-Resistance polarity flip @ 274018.57; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 9745.13; Inducement Warning: Unswept IDM at 9789.84 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 9744.67; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.10R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2651.55; awaiting 3-candle hold; POI: H1 BULLISH_OB [2624.47-2653.53] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2661.13-2679.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2656.88; Pure PA: Support-to-Resistance polarity flip @ 2662.18
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2606.64 (3-candle hold); Liquidity Watch: EQH wicked at 2632.72; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [2608.36-2648.56] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2653.64-2681.60] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2577.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 85919.18; awaiting 3-candle hold; POI: H4 BULLISH_FVG [85811.56-85924.58] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [85929.17-86149.54] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85718.15; Pure PA: Support-to-Resistance polarity flip @ 86052.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 383.57 pt SL (x1.50 Jump gap buffer=575.36 pt) risks $5.75 (5.8%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 58318.56 resting in front of Bullish POI; POI: M15 BEARISH_OB [64489.52-64747.38] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 64056.81; Pure PA: Support-to-Resistance polarity flip @ 64474.71
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 40945.93 (4-candle hold); POI: H4 BEARISH_IFVG [41259.46-41916.92] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 301.87 (4-candle hold); POI: H1 BULLISH_BREAKER [300.36-305.57] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [305.65-307.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 305.57; Pure PA: Support-to-Resistance polarity flip @ 303.31; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 16081.23; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [15939.31-16045.13] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [16270.75-16347.80] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 16129.01; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: P4HH swept at 5502.27 (3-candle hold); POI: H4 BULLISH_IFVG [5455.86-5465.74] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [5492.37-5497.42] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5483.31; MACRO_INVALIDATED: BEARISH entry zone [5493.54-5496.25] reaches/exceeds H4 invalidation 5431.99

