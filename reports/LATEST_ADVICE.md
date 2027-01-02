# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-02 08:23:17 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2953.77; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 2894.72; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2939.25-2981.11] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 2981.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [58.99-59.49] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 58.38; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: MACRO_INVALIDATED: Liquidity: P4HH swept at 1018066.25 (2-candle hold); POI: H4 BULLISH_FVG [1014203.29-1016204.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1014203.29; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [1019206.83-1019956.20] reaches/exceeds H4 invalidation 978001.16
- 1HZ50V: MACRO_INVALIDATED: Liquidity: PDH swept at 283210.60 (4-candle hold); POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [282501.63-283560.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 280624.19; Pure PA: Support-to-Resistance polarity flip @ 282547.68; MACRO_INVALIDATED: BEARISH entry zone [283406.61-283790.71] reaches/exceeds H4 invalidation 277322.93

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2953.77; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 2894.72; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2939.25-2981.11] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 2981.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [58.99-59.49] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 58.38; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 1018066.25 (2-candle hold); POI: H4 BULLISH_FVG [1014203.29-1016204.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1014203.29; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [1019206.83-1019956.20] reaches/exceeds H4 invalidation 978001.16
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: PDH swept at 283210.60 (4-candle hold); POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [282501.63-283560.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 280624.19; Pure PA: Support-to-Resistance polarity flip @ 282547.68; MACRO_INVALIDATED: BEARISH entry zone [283406.61-283790.71] reaches/exceeds H4 invalidation 277322.93
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9719.70 (2-candle hold); M15 MSS: Bearish body close shift below 9732.07; POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9721.30; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2684.68 (4-candle hold); POI: H1 BULLISH_IFVG [2651.68-2653.79] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2676.81; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2587.95 (4-candle hold); POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2617.79-2640.33] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2581.37; Pure PA: Support-to-Resistance polarity flip @ 2606.64; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 85009.61 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [85077.34-85237.89] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [115741.91-115990.42] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [116394.27-116582.12] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 116359.93; Pure PA: Support-to-Resistance polarity flip @ 116778.85
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 67679.24; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [66583.58-67510.84] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [67507.57-67678.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 67346.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [41770.20-41819.19] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [42279.73-43759.91] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41848.14; Pure PA: Support-to-Resistance polarity flip @ 41725.29; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 318.77 (2-candle hold); Liquidity: BSL swept at 320.08 (2-candle hold); POI: H4 BULLISH_IFVG [316.11-320.39] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [322.16-324.58] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 317.75; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 15882.94; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15791.88-15916.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [15949.75-16013.15] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15916.60; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5437.12 (3-candle hold); POI: H4 BULLISH_FVG [5416.34-5439.96] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5436.02-5448.24] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5435.59; Pure PA: Support-to-Resistance polarity flip @ 5447.01; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)

