# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-24 12:47:53 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 33/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `81` W+L trades (`48W / 33L / 7BE`)
- **Rolling Win Rate**: **59.3%**
- **Profit Factor**: **0.72** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.55**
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
- JD75: H1_M15_UNALIGNED: Liquidity: SSL swept at 2834.80 (3-candle hold); POI: H4 BULLISH_IFVG [2792.36-2834.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2834.80; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 29.47; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [30.58-30.93] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 29.47; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1016443.41 (4-candle hold); POI: H1 BULLISH_FVG [1015300.49-1016965.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [1020110.44-1021745.20] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1015201.98; Pure PA: Support-to-Resistance polarity flip @ 1016561.91; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: PDH swept at 250964.41 (3-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 250102.97; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Maintain strict limit pullback execution thresholds on CRASH1000 while ensuring M15 structural displacement validates entry candles.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2834.80 (3-candle hold); POI: H4 BULLISH_IFVG [2792.36-2834.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2834.80; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 29.47; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [30.58-30.93] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 29.47; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1016443.41 (4-candle hold); POI: H1 BULLISH_FVG [1015300.49-1016965.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [1020110.44-1021745.20] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1015201.98; Pure PA: Support-to-Resistance polarity flip @ 1016561.91; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 250964.41 (3-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 250102.97; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9974.43 (4-candle hold); POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9974.51-9998.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9962.81; Pure PA: Support-to-Resistance polarity flip @ 9976.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2750.74-2750.98] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2954.62 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2750.74
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2397.96 (2-candle hold); POI: H4 BULLISH_IFVG [2413.63-2422.22] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2369.43-2449.55] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2401.50; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [85844.60-86052.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [85932.41-86153.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 86047.24; Pure PA: Support-to-Resistance polarity flip @ 86153.09; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **JD25**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [118744.81-120320.59] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120549.27-121074.03] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 120049.07; MACRO_INVALIDATED: BULLISH entry zone [119474.52-119590.88] reaches/falls below H4 invalidation 122389.10
- **JD50**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [55754.38-56030.16] (NO_IDM_NEEDED)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 43684.09; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [43684.09-43851.17] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43832.25; Pure PA: Support-to-Resistance polarity flip @ 43531.98; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [334.74-335.21] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [336.69-341.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 338.65; Pure PA: Support-to-Resistance polarity flip @ 340.44
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16532.19-16627.10] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16640.45-16774.58] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16629.38
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5472.79-5501.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5474.24; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

