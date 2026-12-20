# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-20 14:18:02 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 29/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2998.12; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [2979.85-2983.95] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2998.12; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 28.11; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [27.90-27.93] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: MACRO_INVALIDATED: Liquidity: PDL swept at 1021562.94 (4-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1030679.51-1036337.56] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1026228.47; MACRO_INVALIDATED: BULLISH entry zone [1022021.02-1022818.10] reaches/falls below H4 invalidation 1024077.07
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: PDH swept at 255361.59 (3-candle hold); POI: H4 BULLISH_BREAKER [251268.72-257167.42] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [257777.62-263272.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 253456.49; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Refine the profit-lock trigger threshold to allow a minimum of 0.5R excursion before engaging break-even ratcheting to prevent premature truncation of winning trades.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2998.12; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [2979.85-2983.95] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2998.12; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 28.11; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [27.90-27.93] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: PDL swept at 1021562.94 (4-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1030679.51-1036337.56] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1026228.47; MACRO_INVALIDATED: BULLISH entry zone [1022021.02-1022818.10] reaches/falls below H4 invalidation 1024077.07
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 255361.59 (3-candle hold); POI: H4 BULLISH_BREAKER [251268.72-257167.42] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [257777.62-263272.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 253456.49; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9907.56-9939.17] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9992.82-9998.15] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2962.97 (4-candle hold); M15 MSS: Bullish body close shift above 2960.42; POI: H1 BULLISH_FVG [2960.42-2965.14] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3057.36-3117.35] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2989.52; Pure PA: Support-to-Resistance polarity flip @ 2969.94; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2115.16 (3-candle hold); POI: H1 BULLISH_OB [2063.21-2102.04] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2104.06-2192.08] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 2126.06; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [85247.97-85421.06] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85399.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 122707.70 (2-candle hold); POI: H4 BULLISH_IFVG [121724.31-121982.46] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [123159.80-123559.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 122574.81; Pure PA: Support-to-Resistance polarity flip @ 123363.17; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 56912.94 (3-candle hold); POI: H4 BULLISH_FVG [55754.38-56030.16] (NO_IDM_NEEDED); POI: M15 BEARISH_BREAKER [56291.02-57009.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 55639.56; Pure PA: Support-to-Resistance polarity flip @ 56212.59; MACRO_INVALIDATED: BEARISH SL 57024.88 sits beyond H4 invalidation 56961.37
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42073.89 (3-candle hold); POI: H4 BULLISH_IFVG [41135.95-41817.70] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43048.93-43216.43] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 410.67; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [405.09-411.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [418.81-428.09] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 416.21; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 16198.85; POI: H4 BULLISH_BREAKER [16104.75-16181.64] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [16197.16-16198.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16164.45; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [5628.82-5639.99] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5619.86; Pure PA: Support-to-Resistance polarity flip @ 5641.81

