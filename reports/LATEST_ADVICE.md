# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-27 16:57:27 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2838.20 (4-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2940.65-3001.09] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2874.87; Pure PA: Support-to-Resistance polarity flip @ 2914.32; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [40.91-42.64] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- 1HZ25V: MACRO_INVALIDATED: Liquidity: PDL swept at 1008674.69 (2-candle hold); POI: H4 BULLISH_IFVG [1004231.39-1008674.69] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1004231.39; Pure PA: Support-to-Resistance polarity flip @ 1008674.69; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [1006115.23-1006790.85] reaches/falls below H4 invalidation 1020579.84
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 261065.33 (2-candle hold); POI: H4 BULLISH_FVG [259868.47-259880.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 259141.97; Pure PA: Support-to-Resistance polarity flip @ 262091.77; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2838.20 (4-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2940.65-3001.09] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2874.87; Pure PA: Support-to-Resistance polarity flip @ 2914.32; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [40.91-42.64] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: PDL swept at 1008674.69 (2-candle hold); POI: H4 BULLISH_IFVG [1004231.39-1008674.69] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1004231.39; Pure PA: Support-to-Resistance polarity flip @ 1008674.69; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [1006115.23-1006790.85] reaches/falls below H4 invalidation 1020579.84
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 261065.33 (2-candle hold); POI: H4 BULLISH_FVG [259868.47-259880.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 259141.97; Pure PA: Support-to-Resistance polarity flip @ 262091.77; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9884.10 (4-candle hold); POI: H1 BULLISH_IFVG [9870.10-9882.16] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9885.24-9903.44] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9884.10; Pure PA: Support-to-Resistance polarity flip @ 9888.21; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.80R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2718.68; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [2710.76-2737.25] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2759.06-2794.75] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2753.86; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2536.30 (4-candle hold); M15 MSS: Bearish body close shift below 2487.84; POI: H4 BULLISH_IFVG [2449.92-2459.47] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2500.57-2557.78] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2482.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [84555.87-84869.55] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [85767.15-85789.36] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85283.96
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 124223.32 (2-candle hold); M15 MSS: Bearish body close shift below 124436.34; POI: H4 BULLISH_FVG [123998.52-124223.32] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [124423.34-124436.34] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 123998.52; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.46R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 60181.79; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [59952.83-60038.84] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [60806.02-61183.20] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 60018.31; Pure PA: Support-to-Resistance polarity flip @ 60928.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [41856.20-43192.61] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 43047.07; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 343.53 (2-candle hold); POI: H1 BULLISH_OB [340.03-347.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [350.80-357.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 348.94; Pure PA: Support-to-Resistance polarity flip @ 350.23; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [15997.33-16062.05] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16163.28; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_BREAKER [5438.57-5474.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5442.88

