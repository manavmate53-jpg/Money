# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-31 23:57:47 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 2973.99; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2965.46-2974.18] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2965.67; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [54.06-54.45] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [55.86-56.63] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 55.67; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 986694.96; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 984356.52; POI: H4 BULLISH_FVG [981252.27-987498.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [984356.52-988836.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 987187.30; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: SSL swept at 274018.57 (2-candle hold); Liquidity: PDH swept at 275057.87 (3-candle hold); M15 MSS: Bearish body close shift below 275810.23; POI: H1 BULLISH_OB [273548.33-275603.53] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [275057.87-276820.43] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 274866.49; Pure PA: Support-to-Resistance polarity flip @ 276820.43; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 2973.99; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2965.46-2974.18] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2965.67; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [54.06-54.45] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [55.86-56.63] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 55.67; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 986694.96; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 984356.52; POI: H4 BULLISH_FVG [981252.27-987498.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [984356.52-988836.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 987187.30; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 274018.57 (2-candle hold); Liquidity: PDH swept at 275057.87 (3-candle hold); M15 MSS: Bearish body close shift below 275810.23; POI: H1 BULLISH_OB [273548.33-275603.53] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [275057.87-276820.43] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 274866.49; Pure PA: Support-to-Resistance polarity flip @ 276820.43; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [9745.13-9752.96] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 9983.61 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 9758.49
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 2661.13; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2645.07-2651.55] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [2661.13-2679.45] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2656.88; Pure PA: Support-to-Resistance polarity flip @ 2662.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2651.66 (4-candle hold); POI: H4 BULLISH_IFVG [2608.36-2648.56] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2653.64-2681.60] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2656.13; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 85919.18 (3-candle hold); POI: H4 BULLISH_IFVG [85932.41-86153.09] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [85929.17-86149.54] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 86056.02; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 117458.78; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [116394.27-116582.12] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [118607.73-119918.59] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117458.78; Pure PA: Support-to-Resistance polarity flip @ 117888.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 63826.74 (4-candle hold); POI: M15 BEARISH_OB [64489.52-64747.38] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 64056.81; Pure PA: Support-to-Resistance polarity flip @ 64474.71; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [41259.46-41916.92] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 305.57 (4-candle hold); POI: H1 BULLISH_OB [296.74-300.09] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [305.65-307.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 305.94; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [15939.31-16045.13] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16153.48-16158.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16078.63; Pure PA: Support-to-Resistance polarity flip @ 16129.01; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=15.0% < 55% or avg_r=-0.47R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5455.86-5465.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5489.21-5493.68] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5474.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

