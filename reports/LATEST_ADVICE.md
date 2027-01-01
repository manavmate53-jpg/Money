# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-01 23:28:35 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2975.04; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2961.93-2963.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2965.67; Pure PA: Support-to-Resistance polarity flip @ 2981.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 56.05; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 56.53; POI: H4 BULLISH_IFVG [54.06-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56.61-56.93] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56.04; Pure PA: Support-to-Resistance polarity flip @ 56.69; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQL swept at 999863.94 (4-candle hold); POI: H4 BULLISH_IFVG [993202.28-995298.08] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 1008632.59 resting in front of Bearish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 285215.10 (3-candle hold); POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [283638.05-284203.71] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 282736.13; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2975.04; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2961.93-2963.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2965.67; Pure PA: Support-to-Resistance polarity flip @ 2981.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 56.05; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 56.53; POI: H4 BULLISH_IFVG [54.06-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56.61-56.93] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56.04; Pure PA: Support-to-Resistance polarity flip @ 56.69; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 999863.94 (4-candle hold); POI: H4 BULLISH_IFVG [993202.28-995298.08] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 1008632.59 resting in front of Bearish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 285215.10 (3-candle hold); POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [283638.05-284203.71] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 282736.13; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9761.31 (2-candle hold); POI: H4 BULLISH_IFVG [9748.67-9751.53] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9756.58; Pure PA: Support-to-Resistance polarity flip @ 9758.49; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2668.94 (4-candle hold); POI: H1 BULLISH_OB [2597.79-2640.07] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2656.88; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2543.40; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2617.79-2640.33] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2585.21; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 85661.67 (4-candle hold); Liquidity Watch: P4HH wicked at 85812.60; awaiting 3-candle hold; POI: H4 BEARISH_IFVG [85680.88-85712.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85680.88; Pure PA: Support-to-Resistance polarity flip @ 85661.67; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 115338.29; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [115438.97-116185.11] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [116394.27-116582.12] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 116106.70; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 67089.46; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [64906.88-66065.92] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [67334.13-67338.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 67050.40; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=15.0% < 55% or avg_r=-0.47R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [41620.37-41657.05] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [42279.73-43759.91] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41970.06; Pure PA: Support-to-Resistance polarity flip @ 41917.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 318.80 (3-candle hold); POI: H4 BULLISH_IFVG [307.91-309.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [316.11-320.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 314.90; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15791.88-15916.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [15949.75-16013.15] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 15949.75; Pure PA: Support-to-Resistance polarity flip @ 15973.95; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 5402.60; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_FVG [5395.90-5398.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5409.60-5435.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5402.60; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

