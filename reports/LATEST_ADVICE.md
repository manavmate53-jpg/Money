# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-01 13:28:10 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2976.03; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2967.59-2984.59] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2972.34; Pure PA: Support-to-Resistance polarity flip @ 2971.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 59.59 (4-candle hold); POI: H4 BULLISH_FVG [57.44-57.79] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [59.37-60.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 57.44; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 980596.40; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [974416.44-981252.27] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [981637.12-984456.81] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 980412.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [281455.19-281543.68] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 280624.19

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2976.03; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2967.59-2984.59] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2972.34; Pure PA: Support-to-Resistance polarity flip @ 2971.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 59.59 (4-candle hold); POI: H4 BULLISH_FVG [57.44-57.79] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [59.37-60.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 57.44; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 980596.40; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [974416.44-981252.27] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [981637.12-984456.81] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 980412.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [281455.19-281543.68] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 280624.19
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 9744.67; awaiting 2-candle hold; Liquidity: BSL swept at 9748.67 (4-candle hold); POI: M15 BULLISH_IFVG [9741.63-9743.88] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9748.67; Pure PA: Support-to-Resistance polarity flip @ 9744.67; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2631.74 (4-candle hold); Liquidity Watch: BSL wicked at 2652.04; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 2643.93; POI: H1 BULLISH_OB [2597.79-2640.07] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2645.07-2651.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2656.88; Pure PA: Support-to-Resistance polarity flip @ 2662.18; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2545.97-2593.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2571.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 85607.95 (3-candle hold); POI: H4 BEARISH_IFVG [85680.88-85712.95] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85680.88; Pure PA: Support-to-Resistance polarity flip @ 85661.67; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [116582.12-117458.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [118607.73-119918.59] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117458.78; Pure PA: Support-to-Resistance polarity flip @ 117875.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [64906.88-66065.92] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [65403.67-66184.69] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 65364.98; Pure PA: Support-to-Resistance polarity flip @ 66065.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 41917.92 (3-candle hold); POI: H4 BULLISH_IFVG [41471.52-41977.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [42279.73-43759.91] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42361.58; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [307.91-309.18] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [316.11-320.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 309.57
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 15949.75 (2-candle hold); M15 MSS: Bearish body close shift below 15973.95; POI: H1 BULLISH_BREAKER [15887.39-15939.31] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [15949.75-16013.15] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 15939.31; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [5414.82-5453.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5436.02-5448.24] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5427.95; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

