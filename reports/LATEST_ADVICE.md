# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-01 21:07:53 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2981.11; awaiting 3-candle hold; Liquidity: BSL swept at 3018.28 (4-candle hold); POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2987.77-2990.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2972.34; Pure PA: Support-to-Resistance polarity flip @ 2971.59; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [54.06-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [55.92-55.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 53.97; Pure PA: Support-to-Resistance polarity flip @ 56.69; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: MACRO_INVALIDATED: Liquidity: P4HH swept at 997944.23 (2-candle hold); POI: H4 BULLISH_IFVG [993202.28-995298.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 993940.05; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [997726.18-998445.38] reaches/exceeds H4 invalidation 982666.21
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 284901.96 (4-candle hold); POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [283501.74-284289.01] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 282736.13; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2981.11; awaiting 3-candle hold; Liquidity: BSL swept at 3018.28 (4-candle hold); POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2987.77-2990.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2972.34; Pure PA: Support-to-Resistance polarity flip @ 2971.59; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [54.06-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [55.92-55.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 53.97; Pure PA: Support-to-Resistance polarity flip @ 56.69; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 997944.23 (2-candle hold); POI: H4 BULLISH_IFVG [993202.28-995298.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 993940.05; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [997726.18-998445.38] reaches/exceeds H4 invalidation 982666.21
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 284901.96 (4-candle hold); POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [283501.74-284289.01] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 282736.13; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 9744.67; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [9741.59-9743.62] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9748.67; Pure PA: Support-to-Resistance polarity flip @ 9744.67
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2675.86 (4-candle hold); POI: H1 BULLISH_OB [2597.79-2640.07] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2642.34-2652.56] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2645.07; Pure PA: Support-to-Resistance polarity flip @ 2632.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2571.40; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2617.79-2640.33] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2585.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [85680.88-85712.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85661.67; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [115849.95-116176.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [116394.27-116582.12] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 115494.12; Pure PA: Support-to-Resistance polarity flip @ 116580.12; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [64906.88-66065.92] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [66583.58-67510.84] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 41195.98 (3-candle hold); POI: H1 BULLISH_IFVG [41228.20-41436.94] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [41259.46-41916.92] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 41471.52; Pure PA: Support-to-Resistance polarity flip @ 41656.14; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [307.91-309.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [316.11-320.39] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 314.90; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15791.88-15916.44] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [15903.22-16004.96] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15949.75; Pure PA: Support-to-Resistance polarity flip @ 15973.95; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_FVG [5398.67-5399.97] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5409.60-5435.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5415.01; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)

