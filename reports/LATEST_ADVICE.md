# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-21 00:12:33 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 30/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `75` W+L trades (`45W / 30L / 7BE`)
- **Rolling Win Rate**: **60.0%**
- **Profit Factor**: **0.61** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.16**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 3061.12; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [3030.76-3039.75] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3015.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [27.07-27.40] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.40
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 1036855.35 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 1035482.08; Pure PA: Support-to-Resistance polarity flip @ 1037706.77
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 250415.49; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 253040.61; POI: H4 BULLISH_IFVG [247511.95-251268.72] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [257777.62-263272.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 252828.96; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Refine the profit-lock trigger threshold to allow a minimum of 0.5R excursion before engaging break-even ratcheting to prevent premature truncation of winning trades.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 3061.12; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [3030.76-3039.75] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3015.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [27.07-27.40] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.40
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 1036855.35 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 1035482.08; Pure PA: Support-to-Resistance polarity flip @ 1037706.77
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 250415.49; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 253040.61; POI: H4 BULLISH_IFVG [247511.95-251268.72] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [257777.62-263272.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 252828.96; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9907.56-9939.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [9919.57-9946.78] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9908.88; Pure PA: Support-to-Resistance polarity flip @ 9931.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2962.97; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 2958.07; POI: H1 BULLISH_FVG [2974.07-2980.39] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [2998.09-3005.80] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2967.86; Pure PA: Support-to-Resistance polarity flip @ 3002.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [2111.96-2163.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2192.08-2214.28] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2107.74; Pure PA: Support-to-Resistance polarity flip @ 2126.06; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [85137.24-85170.94] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85206.31; Pure PA: Support-to-Resistance polarity flip @ 85375.84
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 123603.84; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [121724.31-121982.46] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [123159.80-123559.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123363.17
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [57592.08-58200.68] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [58200.68-59118.04] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 57846.70; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 43666.87; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [42787.04-43226.36] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43666.87; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **R_100**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 392.68 (2-candle hold); M15 MSS: Bullish body close shift above 396.56; POI: H1 BULLISH_OB [388.29-394.47] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [410.92-414.07] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 403.04; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [399.17-400.36] reaches/falls below H4 invalidation 424.21
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 16230.70; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [16104.75-16181.64] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [16211.21-16250.25] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 5623.00; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5623.46-5641.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5619.86; Pure PA: Support-to-Resistance polarity flip @ 5623.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

