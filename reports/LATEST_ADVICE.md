# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 12:52:42 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 13/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `31` W+L trades (`19W / 12L / 7BE`)
- **Rolling Win Rate**: **61.3%**
- **Profit Factor**: **0.62** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.72**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *Emir Gams: Strict Bearish One-Time Framing (LL+LH+LC)*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.08`** | **1.08%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`3221.17 - 3233.15`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3257.10`** | 35.93 points distance |
| **Take Profit 1 (TP1)** | **`3131.35`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3077.45`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3185.24 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- M15 MSS: Bearish body close shift below 3269.99
- POI: H1 BULLISH_OB [3176.80-3220.84] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_FVG [3295.98-3330.80] (CLEAR_DIRECT_POI)
- Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- k-NN Analogs (k=20): 60.0% win rate, +1.06R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce a mandatory candle close confirmation and a minimum 3-candle buffer past the inducement level before entering any M15 POI retracement.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 30.28 (4-candle hold); POI: H1 BULLISH_OB [29.23-29.83] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [31.15-34.04] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 28.89; Pure PA: Support-to-Resistance polarity flip @ 29.54; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [967349.60-974901.14] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [977508.55-977531.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 970116.79; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Pure PA: Support-to-Resistance polarity flip @ 228572.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 9679.90; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [9674.06-9681.01] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [9689.08-9702.77] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9679.90; Pure PA: Support-to-Resistance polarity flip @ 9688.77; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3006.24; awaiting 2-candle hold; Liquidity: P4HH swept at 3038.39 (3-candle hold); POI: M15 BULLISH_FVG [2978.52-2988.93] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3015.32-3080.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3004.55; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.40R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [2265.59-2266.67] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2280.67; Pure PA: Support-to-Resistance polarity flip @ 2309.52
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [90339.26-90555.13] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [90591.93-90661.16] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 90339.26; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 116529.27 (4-candle hold); POI: H1 BULLISH_IFVG [115707.51-116270.88] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [117004.88-117639.52] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 116380.91; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.19R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [72109.59-75214.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 74219.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 41754.90 (4-candle hold); POI: H4 BULLISH_IFVG [40842.10-41605.93] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 41465.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [398.20-403.47] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 422.32 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 414.90
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 15852.44; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 15877.02; POI: H4 BULLISH_FVG [15811.08-15902.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [15926.81-15992.75] (CLEAR_DIRECT_POI)
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 12.41 pt SL risks $2.48 (2.5%), exceeding $2.00 hard cap.

