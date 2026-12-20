# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-20 17:57:43 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2998.12; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2950.34-2965.36] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2950.34; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 27.04; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.15; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: PDL swept at 1024077.07 (3-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1027036.58-1029075.63] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1031678.59; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 252356.20 (4-candle hold); POI: H4 BULLISH_BREAKER [251268.72-257167.42] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [257777.62-263272.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 253456.49; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Refine the profit-lock trigger threshold to allow a minimum of 0.5R excursion before engaging break-even ratcheting to prevent premature truncation of winning trades.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2998.12; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2950.34-2965.36] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2950.34; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 27.04; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.15; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 1024077.07 (3-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1027036.58-1029075.63] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1031678.59; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 252356.20 (4-candle hold); POI: H4 BULLISH_BREAKER [251268.72-257167.42] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [257777.62-263272.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 253456.49; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9907.56-9939.17] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9979.42-9983.46] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9960.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2994.39; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 2955.24; POI: M15 BULLISH_OB [2925.51-2944.58] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2960.42-2965.14] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2969.94; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [2098.83-2159.24] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2192.08-2214.28] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2178.31; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 85522.21; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 85435.41; POI: H4 BULLISH_IFVG [85247.97-85421.06] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85399.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 123014.95; awaiting 2-candle hold; Liquidity: P4HH swept at 123258.18 (4-candle hold); POI: H4 BULLISH_IFVG [121724.31-121982.46] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [123159.80-123559.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 122574.81; Pure PA: Support-to-Resistance polarity flip @ 123363.17; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [55754.38-56030.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [58200.68-59118.04] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 57068.34; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [42488.98-42616.73] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [42787.04-43226.36] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_FVG [410.92-414.07] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 16198.85; POI: H4 BULLISH_OB [15948.11-16032.05] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16107.85-16142.78] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16063.25; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 5660.07 (2-candle hold); POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [5636.70-5643.07] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5637.57; Pure PA: Support-to-Resistance polarity flip @ 5641.81; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

