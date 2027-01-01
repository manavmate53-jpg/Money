# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-01 05:13:24 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2899.46; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [2918.91-2939.18] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2873.05; Pure PA: Support-to-Resistance polarity flip @ 2905.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: PDH swept at 57.37 (4-candle hold); POI: H4 BULLISH_IFVG [54.06-54.45] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [56.61-56.69] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56.04; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [981252.27-987498.27] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [989442.93-991813.57] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 991314.15
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 280624.19; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 275418.82; POI: H1 BULLISH_BREAKER [277088.89-280259.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 280624.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2899.46; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [2918.91-2939.18] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2873.05; Pure PA: Support-to-Resistance polarity flip @ 2905.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 57.37 (4-candle hold); POI: H4 BULLISH_IFVG [54.06-54.45] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [56.61-56.69] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56.04; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [981252.27-987498.27] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [989442.93-991813.57] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 991314.15
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 280624.19; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 275418.82; POI: H1 BULLISH_BREAKER [277088.89-280259.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 280624.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9720.23 (4-candle hold); POI: M15 BULLISH_IFVG [9727.75-9730.91] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9744.67; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2652.04; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [2624.47-2653.53] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [2652.73-2673.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2656.88; Pure PA: Support-to-Resistance polarity flip @ 2662.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 2579.38 (3-candle hold); POI: H4 BULLISH_OB [2481.28-2577.79] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2584.59-2609.11] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2577.79; Pure PA: Support-to-Resistance polarity flip @ 2606.64; MACRO_INVALIDATED: BULLISH entry zone [2526.26-2532.81] reaches/falls below H4 invalidation 2589.34
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 85919.18; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [85767.15-85789.36] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [85929.17-86149.54] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85718.15; Pure PA: Support-to-Resistance polarity flip @ 85876.59; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 119157.96 (2-candle hold); POI: H4 BULLISH_IFVG [118372.43-118607.73] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [118607.73-119918.59] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 118952.21; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 63252.64; awaiting 2-candle hold; Inducement Warning: Unswept IDM at 58318.56 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [63998.29-64009.88] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 63546.60
- **R_75**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [40774.55-40781.79] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [41259.46-41916.92] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 40837.96
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 310.33; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [300.36-305.57] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 355.24 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 307.39; Pure PA: Support-to-Resistance polarity flip @ 309.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 16067.72; POI: H4 BULLISH_OB [15791.88-15916.44] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [15984.92-16013.15] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 15949.75; Pure PA: Support-to-Resistance polarity flip @ 15989.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 5449.92; awaiting 3-candle hold; POI: H4 BULLISH_BREAKER [5414.82-5453.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5489.21-5493.68] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5458.00; Pure PA: Support-to-Resistance polarity flip @ 5449.92

