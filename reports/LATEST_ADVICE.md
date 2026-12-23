# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-23 10:17:39 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 32/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: SSL swept at 2860.68 (4-candle hold); Liquidity Watch: P4HH wicked at 2883.34; awaiting 3-candle hold; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2876.96-2881.42] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2860.87; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 28.38 (3-candle hold); POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [28.98-29.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 28.59; Pure PA: Support-to-Resistance polarity flip @ 28.69; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQL swept at 1013681.31 (4-candle hold); M15 MSS: Bullish body close shift above 1015341.31; POI: M15 BULLISH_IFVG [1013265.08-1013293.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [1015201.98-1019819.81] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1015201.98; Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 248020.83; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [245400.84-247397.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247980.25; Pure PA: Support-to-Resistance polarity flip @ 247415.82; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2860.68 (4-candle hold); Liquidity Watch: P4HH wicked at 2883.34; awaiting 3-candle hold; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2876.96-2881.42] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2860.87; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 28.38 (3-candle hold); POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [28.98-29.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 28.59; Pure PA: Support-to-Resistance polarity flip @ 28.69; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 1013681.31 (4-candle hold); M15 MSS: Bullish body close shift above 1015341.31; POI: M15 BULLISH_IFVG [1013265.08-1013293.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [1015201.98-1019819.81] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1015201.98; Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 248020.83; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [245400.84-247397.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247980.25; Pure PA: Support-to-Resistance polarity flip @ 247415.82; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9974.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2828.04 (4-candle hold); POI: H1 BULLISH_FVG [2848.50-2859.73] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2873.86-2898.57] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2904.32; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2336.81 (5-candle hold); POI: H4 BULLISH_IFVG [2257.50-2287.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [86097.93-86413.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [86515.95-86835.68] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 86152.45; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQH swept at 124250.62 (3-candle hold); POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123776.52; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 60087.05 (4-candle hold); POI: H4 BULLISH_BREAKER [58200.68-59118.04] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [60938.47-61566.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 59106.27; Pure PA: Support-to-Resistance polarity flip @ 60003.67; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [43002.85-43494.55] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 43324.29
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_FVG [349.56-351.30] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [356.42-360.64] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 352.66; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16532.19-16627.10] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16640.45; Candlestick Trigger: BEARISH_PIN_BAR
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5504.11-5571.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5554.98-5565.28] (NO_IDM_NEEDED); k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)

