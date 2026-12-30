# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-30 04:42:31 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 39/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: PDL swept at 2714.01 (4-candle hold); Liquidity Watch: P4HH wicked at 2732.91; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2686.78-2699.98] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2733.14; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [49.05-50.65] (NO_IDM_NEEDED)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 984714.67 (3-candle hold); M15 MSS: Bearish body close shift below 981782.85; POI: M15 BULLISH_OB [979504.28-983089.21] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [989394.99-990481.71] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 983716.98; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 270839.86 (5-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [269645.66-270112.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 269234.61; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2714.01 (4-candle hold); Liquidity Watch: P4HH wicked at 2732.91; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2686.78-2699.98] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2733.14; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [49.05-50.65] (NO_IDM_NEEDED)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 984714.67 (3-candle hold); M15 MSS: Bearish body close shift below 981782.85; POI: M15 BULLISH_OB [979504.28-983089.21] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [989394.99-990481.71] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 983716.98; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 270839.86 (5-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [269645.66-270112.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 269234.61; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 9828.19 (2-candle hold); POI: M15 BULLISH_IFVG [9824.06-9832.66] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [9840.60-9846.48] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9849.89; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: MACRO_INVALIDATED: Liquidity: EQL swept at 2710.16 (3-candle hold); POI: H1 BULLISH_FVG [2679.56-2704.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2756.98-2841.62] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2736.02; Pure PA: Support-to-Resistance polarity flip @ 2756.98; MACRO_INVALIDATED: BULLISH entry zone [2717.07-2728.11] reaches/falls below H4 invalidation 2756.98
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2590.97-2648.56] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2540.06; Pure PA: Support-to-Resistance polarity flip @ 2578.66; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: MACRO_INVALIDATED: Liquidity: EQH swept at 85611.76 (4-candle hold); POI: H4 BULLISH_FVG [85400.83-85446.35] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [85514.17-85747.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85400.83; MACRO_INVALIDATED: BEARISH entry zone [85561.53-85603.76] reaches/exceeds H4 invalidation 84541.42
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [118096.13-119093.83] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [119585.17-119621.75] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 118889.60; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [63339.76-63493.32] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [63653.88-63730.57] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 63508.57; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 44075.24 (2-candle hold); POI: H4 BULLISH_OB [42279.73-43759.91] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43627.62; Pure PA: Support-to-Resistance polarity flip @ 44126.36; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 319.38 (2-candle hold); POI: H4 BEARISH_FVG [321.43-324.05] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 324.05; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 16088.86 (2-candle hold); POI: H4 BULLISH_FVG [16028.74-16045.02] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [16025.58-16128.56] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16027.90; Pure PA: Support-to-Resistance polarity flip @ 16043.57; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 5401.27 (4-candle hold); M15 MSS: Bullish body close shift above 5390.01; POI: H1 BULLISH_IFVG [5390.01-5411.15] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5414.82-5453.91] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 5410.48; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

