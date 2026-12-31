# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-31 03:58:03 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 40/30)`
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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2872.84-2882.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2797.44; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: PDH swept at 51.50 (3-candle hold); POI: H4 BULLISH_FVG [49.05-50.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [51.50-51.85] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 52.51; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 975563.17 (5-candle hold); POI: H1 BULLISH_IFVG [983935.14-986030.09] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [989394.99-990481.71] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 983400.33; Pure PA: Support-to-Resistance polarity flip @ 990481.71; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [273548.33-275603.53] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [277756.60-277773.80] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 274866.49; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2872.84-2882.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2797.44; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 51.50 (3-candle hold); POI: H4 BULLISH_FVG [49.05-50.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [51.50-51.85] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 52.51; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 975563.17 (5-candle hold); POI: H1 BULLISH_IFVG [983935.14-986030.09] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [989394.99-990481.71] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 983400.33; Pure PA: Support-to-Resistance polarity flip @ 990481.71; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [273548.33-275603.53] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [277756.60-277773.80] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 274866.49; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 9793.84; POI: M15 BULLISH_IFVG [9787.24-9789.88] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9816.83-9848.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9793.14; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: H1 BEARISH_OB [2618.07-2669.60] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2630.55
- **1HZ100V**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2481.28-2577.79] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2659.24-2704.09] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2608.36; Pure PA: Support-to-Resistance polarity flip @ 2648.56; MACRO_INVALIDATED: BEARISH entry zone [2677.88-2685.45] reaches/exceeds H4 invalidation 2585.45
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 85434.90 (3-candle hold); Liquidity Watch: BSL wicked at 85515.49; awaiting 3-candle hold; POI: H1 BEARISH_FVG [85514.92-85724.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85400.83; Pure PA: Support-to-Resistance polarity flip @ 85485.60; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 115028.23 (5-candle hold); POI: H1 BULLISH_IFVG [115438.97-116185.11] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [118607.73-119918.59] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 66184.69 (4-candle hold); POI: H4 BULLISH_OB [62828.06-64056.81] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.51R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 42361.58; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 42306.29; POI: H4 BULLISH_IFVG [42037.28-42377.86] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [42279.73-43759.91] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42361.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [305.57-305.94] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 305.94; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [15905.74-15937.29] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16028.74-16041.83] (NO_IDM_NEEDED)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5435.61 (4-candle hold); M15 MSS: Bullish body close shift above 5445.92; POI: H4 BULLISH_BREAKER [5414.82-5453.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5465.74-5497.88] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5458.00; Pure PA: Support-to-Resistance polarity flip @ 5454.13; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

