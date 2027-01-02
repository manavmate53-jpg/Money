# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-02 12:43:21 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2848.64; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2939.25-2981.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2843.47; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.15R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 59.11 (3-candle hold); M15 MSS: Bearish body close shift below 59.82; POI: H4 BULLISH_FVG [57.46-58.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 58.38; Pure PA: Support-to-Resistance polarity flip @ 59.15; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 1018066.25 (2-candle hold); POI: H4 BULLISH_FVG [1014203.29-1014719.35] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1014203.29; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [1014277.08-1014977.44] reaches/exceeds H4 invalidation 986550.50
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 282076.88; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [283052.47-283560.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 282736.13; Pure PA: Support-to-Resistance polarity flip @ 282882.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2848.64; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2801.87-2877.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2939.25-2981.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2843.47; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.15R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 59.11 (3-candle hold); M15 MSS: Bearish body close shift below 59.82; POI: H4 BULLISH_FVG [57.46-58.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 58.38; Pure PA: Support-to-Resistance polarity flip @ 59.15; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 1018066.25 (2-candle hold); POI: H4 BULLISH_FVG [1014203.29-1014719.35] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1014203.29; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [1014277.08-1014977.44] reaches/exceeds H4 invalidation 986550.50
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 282076.88; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [273559.91-280624.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [283052.47-283560.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 282736.13; Pure PA: Support-to-Resistance polarity flip @ 282882.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 9716.75; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9721.30; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2585.40-2683.34] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2756.98-2841.62] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2719.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2455.84-2475.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2481.28-2577.79] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 85009.61; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [84943.13-85046.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [85077.34-85237.89] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [114591.42-114951.36] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [115139.58-115645.57] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 66228.29 (4-candle hold); POI: H4 BULLISH_FVG [66037.31-66148.23] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [67246.90-68067.68] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 67041.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 41917.42 (3-candle hold); Liquidity Watch: BSL wicked at 42371.64; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [41471.52-41977.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [42279.73-43759.91] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41848.14; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 327.24 (2-candle hold); POI: H4 BULLISH_IFVG [316.11-320.39] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 326.13; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15791.88-15916.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [15846.21-15882.94] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 15849.16; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=7.09, H4 conf=0.71); k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5437.12 (3-candle hold); POI: H4 BULLISH_FVG [5416.34-5416.72] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5436.02-5448.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5435.59; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

