# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-01 08:08:07 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2899.46 (4-candle hold); POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2965.46-2974.18] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2973.31; Pure PA: Support-to-Resistance polarity flip @ 2971.59; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 57.44; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [56.61-56.93] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56.63; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [974416.44-981252.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [981252.27-987498.27] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 983397.40; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 280624.19

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2899.46 (4-candle hold); POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2965.46-2974.18] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2973.31; Pure PA: Support-to-Resistance polarity flip @ 2971.59; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 57.44; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [56.61-56.93] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 56.63; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [974416.44-981252.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [981252.27-987498.27] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 983397.40; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 280624.19
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9720.23 (5-candle hold); POI: M15 BULLISH_OB [9728.07-9738.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9744.67; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2652.04 (3-candle hold); POI: H1 BULLISH_IFVG [2609.49-2623.09] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2645.07-2651.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2645.07; Pure PA: Support-to-Resistance polarity flip @ 2662.18; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2587.95 (2-candle hold); Liquidity: EQH swept at 2632.72 (4-candle hold); POI: H4 BULLISH_OB [2481.28-2577.79] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2577.79; Pure PA: Support-to-Resistance polarity flip @ 2606.64; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 85751.80; awaiting 3-candle hold; Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [85811.56-85924.58] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85680.88; Pure PA: Support-to-Resistance polarity flip @ 85751.80
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 119157.96 (3-candle hold); POI: H4 BULLISH_OB [116582.12-117458.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [118607.73-119918.59] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117830.18; Pure PA: Support-to-Resistance polarity flip @ 117888.71; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 64641.58; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 64612.35; Inducement Warning: Unswept IDM at 58318.56 resting in front of Bullish POI; POI: M15 BEARISH_OB [64489.52-64747.38] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 64474.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 40458.16 (5-candle hold); POI: H4 BULLISH_FVG [41471.52-41542.11] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [41259.46-41916.92] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41471.52; Pure PA: Support-to-Resistance polarity flip @ 41917.92; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: POI: H1 BULLISH_BREAKER [300.36-305.57] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [307.10-311.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 308.41; Pure PA: Support-to-Resistance polarity flip @ 309.18; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [15791.88-15916.44] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 16307.906 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 16042.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5449.92 (4-candle hold); POI: H4 BULLISH_BREAKER [5414.82-5453.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5489.21-5493.68] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5447.01; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

