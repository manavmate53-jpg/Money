# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-24 06:22:52 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 33/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `79` W+L trades (`46W / 33L / 7BE`)
- **Rolling Win Rate**: **58.2%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$87.02**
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
- JD75: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2792.36-2834.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2883.34; Pure PA: Support-to-Resistance polarity flip @ 2860.87; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: PDH swept at 30.70 (4-candle hold); POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [30.48-31.05] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 29.47; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1016561.91 (4-candle hold); POI: H1 BULLISH_FVG [1015300.49-1016965.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Pure PA: Support-to-Resistance polarity flip @ 1018224.02; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 249856.78; Pure PA: Support-to-Resistance polarity flip @ 249420.90; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2792.36-2834.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2883.34; Pure PA: Support-to-Resistance polarity flip @ 2860.87; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 30.70 (4-candle hold); POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [30.48-31.05] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 29.47; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1016561.91 (4-candle hold); POI: H1 BULLISH_FVG [1015300.49-1016965.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Pure PA: Support-to-Resistance polarity flip @ 1018224.02; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 249856.78; Pure PA: Support-to-Resistance polarity flip @ 249420.90; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 9931.82; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9950.88; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2728.92 (4-candle hold); POI: H4 BEARISH_FVG [2804.46-2814.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2748.99; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2371.71-2386.06] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2386.06-2452.98] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2404.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 85773.72; awaiting 3-candle hold; POI: H4 BULLISH_BREAKER [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [86115.36-86162.85] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 86056.21; Candlestick Trigger: BULLISH_PIN_BAR
- **JD25**: MACRO_INVALIDATED: Liquidity: PDL swept at 120833.95 (3-candle hold); POI: H4 BULLISH_FVG [120549.27-121074.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [121436.03-122479.33] (NO_IDM_NEEDED); MACRO_INVALIDATED: BULLISH entry zone [120766.72-120856.58] reaches/falls below H4 invalidation 122389.10
- **JD50**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 57335.84; POI: H4 BULLISH_OB [56020.67-56958.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [58408.15-59377.17] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 57312.88; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [43082.91-43171.82] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [43690.06-44087.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43853.28
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 342.74; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [336.69-341.06] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [356.42-360.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 338.65; Pure PA: Support-to-Resistance polarity flip @ 345.62; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 16664.65 (2-candle hold); POI: H4 BULLISH_OB [16532.19-16627.10] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16640.45; Pure PA: Support-to-Resistance polarity flip @ 16702.02; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 5474.24 (2-candle hold); POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5472.79-5501.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5474.24; Pure PA: Support-to-Resistance polarity flip @ 5465.96; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=-0.06R <= +0.15R)

