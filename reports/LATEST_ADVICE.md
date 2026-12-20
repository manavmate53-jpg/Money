# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-20 21:42:36 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2950.34-2958.79] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2998.12; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [27.05-27.40] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.40
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1030679.51-1036337.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1025457.66; Pure PA: Support-to-Resistance polarity flip @ 1031678.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 252438.77; awaiting 2-candle hold; Liquidity: EQH swept at 255340.11 (4-candle hold); M15 MSS: Bearish body close shift below 253040.61; POI: H4 BULLISH_BREAKER [251268.72-257167.42] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [257777.62-263272.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 253456.49; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Refine the profit-lock trigger threshold to allow a minimum of 0.5R excursion before engaging break-even ratcheting to prevent premature truncation of winning trades.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2950.34-2958.79] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2998.12; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [27.05-27.40] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.40
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1030679.51-1036337.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1025457.66; Pure PA: Support-to-Resistance polarity flip @ 1031678.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 252438.77; awaiting 2-candle hold; Liquidity: EQH swept at 255340.11 (4-candle hold); M15 MSS: Bearish body close shift below 253040.61; POI: H4 BULLISH_BREAKER [251268.72-257167.42] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [257777.62-263272.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 253456.49; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9939.17 (3-candle hold); POI: H4 BULLISH_OB [9907.56-9939.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9950.27-9960.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9929.98; Pure PA: Support-to-Resistance polarity flip @ 9922.62; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2915.72; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 2766.46 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [2960.42-2965.14] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2955.24
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 2102.54 (2-candle hold); POI: H1 BULLISH_OB [2063.21-2102.04] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2192.08-2214.28] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2107.74; Pure PA: Support-to-Resistance polarity flip @ 2126.06; MACRO_INVALIDATED: BULLISH entry zone [2096.43-2103.03] reaches/falls below H4 invalidation 2150.34
- **JD10**: MACRO_INVALIDATED: Liquidity: BSL swept at 85275.53 (3-candle hold); POI: H1 BULLISH_IFVG [85162.17-85261.49] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85247.97; MACRO_INVALIDATED: BEARISH entry zone [85305.63-85354.58] reaches/exceeds H4 invalidation 84894.08
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 122707.70 (3-candle hold); POI: H4 BULLISH_IFVG [121724.31-121982.46] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [122932.03-123392.29] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 122251.46; Pure PA: Support-to-Resistance polarity flip @ 123363.17; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [56958.03-57284.68] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [58200.68-59118.04] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 57592.08; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [42787.04-43226.36] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [42992.08-43392.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42850.16; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **R_100**: MACRO_INVALIDATED: Liquidity: P4HL swept at 392.68 (3-candle hold); POI: M15 BULLISH_IFVG [393.25-393.54] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [396.71-403.04] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 403.04; MACRO_INVALIDATED: BULLISH entry zone [393.43-394.57] reaches/falls below H4 invalidation 424.21
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16189.94 (4-candle hold); POI: H4 BULLISH_BREAKER [16104.75-16181.64] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16162.19-16195.99] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16164.45; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5656.89 (5-candle hold); POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5623.46-5641.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5614.33; Pure PA: Support-to-Resistance polarity flip @ 5615.23; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

