# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-01 11:47:52 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 3018.13; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2973.31
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [56.61-56.93] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [59.37-60.82] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 57.44; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 982130.57 (2-candle hold); POI: H4 BULLISH_OB [974416.44-981252.27] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_FVG [983815.45-983915.36] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 983397.40; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1781.90 pt SL risks $8.91 (8.9%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 3018.13; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2973.31
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [56.61-56.93] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [59.37-60.82] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 57.44; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 982130.57 (2-candle hold); POI: H4 BULLISH_OB [974416.44-981252.27] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_FVG [983815.45-983915.36] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 983397.40; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1781.90 pt SL risks $8.91 (8.9%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9744.67 (3-candle hold); Liquidity: P4HH swept at 9748.67 (2-candle hold); POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 9744.67; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.35R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [2584.90-2611.14] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2645.07-2651.55] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2617.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2481.28-2577.79] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2584.59-2609.11] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2606.64
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [85680.88-85712.95] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85680.88; Pure PA: Support-to-Resistance polarity flip @ 85741.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [116582.12-117458.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [118607.73-119918.59] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117830.18; Pure PA: Support-to-Resistance polarity flip @ 117888.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [64621.83-64691.15] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [65403.67-66184.69] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 64773.93; Pure PA: Support-to-Resistance polarity flip @ 66065.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [41382.89-41849.59] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [43115.68-43877.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41471.52; Pure PA: Support-to-Resistance polarity flip @ 41917.92; MACRO_INVALIDATED: BEARISH entry zone [43263.52-43348.61] reaches/exceeds H4 invalidation 42241.00
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [307.91-309.18] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [316.11-320.39] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 312.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16026.01 (4-candle hold); POI: H4 BULLISH_IFVG [15939.31-16045.13] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15949.75; Pure PA: Support-to-Resistance polarity flip @ 16042.41; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 5437.12; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [5414.82-5453.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5489.21-5493.68] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5438.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

