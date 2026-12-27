# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-27 05:47:53 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 36/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: EQH swept at 2944.55 (3-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2947.05-2982.41] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2928.89; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 42.21 (3-candle hold); POI: H4 BULLISH_FVG [39.89-40.50] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [41.89-42.00] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 998722.91; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [997371.88-999115.26] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 998722.91; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 262980.21 (4-candle hold); POI: H4 BULLISH_FVG [260668.14-265084.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 265084.91; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2944.55 (3-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2947.05-2982.41] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2928.89; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 42.21 (3-candle hold); POI: H4 BULLISH_FVG [39.89-40.50] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [41.89-42.00] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 998722.91; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [997371.88-999115.26] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 998722.91; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 262980.21 (4-candle hold); POI: H4 BULLISH_FVG [260668.14-265084.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 265084.91; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9853.71 (5-candle hold); POI: M15 BULLISH_IFVG [9869.37-9882.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [9896.49-9917.36] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9888.21; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2778.29; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2755.41-2772.66] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2783.31-2842.95] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2765.15; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [2386.06-2452.98] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2456.92-2474.10] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2456.79; Pure PA: Support-to-Resistance polarity flip @ 2475.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 84555.87 (4-candle hold); POI: M15 BULLISH_FVG [84627.98-84642.54] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [84723.91-84785.60] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 84773.02; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 123629.29 (2-candle hold); POI: H4 BULLISH_IFVG [121436.03-122479.33] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [123631.12-123996.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 122982.53; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [60938.47-61566.60] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [61849.58-61995.31] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 61295.42; Candlestick Trigger: BEARISH_PIN_BAR
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [39790.82-40699.22] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [41856.20-43192.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41856.20
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 359.21 (3-candle hold); POI: M15 BULLISH_IFVG [353.28-355.20] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [362.54-366.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 356.58; Pure PA: Support-to-Resistance polarity flip @ 355.10; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 15901.75 (5-candle hold); POI: H1 BULLISH_OB [15901.75-15954.26] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16107.85-16142.78] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16062.05; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [5438.57-5474.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [5496.63-5519.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5488.44

