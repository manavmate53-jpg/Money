# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-22 16:21:18 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 31/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: SSL swept at 2881.42 (4-candle hold); POI: M15 BULLISH_FVG [2903.21-2915.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2921.45; Pure PA: Support-to-Resistance polarity flip @ 2958.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [28.59-29.48] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 1015201.98; awaiting 2-candle hold; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_BREAKER [1013868.85-1016705.26] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 1013865.87; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: PDL swept at 245102.04 (4-candle hold); POI: H4 BULLISH_FVG [244652.98-245214.75] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 247397.74; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2881.42 (4-candle hold); POI: M15 BULLISH_FVG [2903.21-2915.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2921.45; Pure PA: Support-to-Resistance polarity flip @ 2958.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [28.59-29.48] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 1015201.98; awaiting 2-candle hold; POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_BREAKER [1013868.85-1016705.26] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 1013865.87; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 245102.04 (4-candle hold); POI: H4 BULLISH_FVG [244652.98-245214.75] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 247397.74; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 9952.62; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 9947.83; POI: H4 BULLISH_IFVG [9919.57-9946.78] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9950.27-9960.73] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9928.62; Pure PA: Support-to-Resistance polarity flip @ 9946.78; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2907.93; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2885.54-2922.05] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2953.54 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2908.61; Pure PA: Support-to-Resistance polarity flip @ 2908.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2030.79 (5-candle hold); M15 MSS: Bullish body close shift above 2072.88; POI: H4 BULLISH_OB [2030.79-2120.43] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2167.50-2213.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2120.43; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 85836.48; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [85569.19-85844.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [85844.60-86052.50] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85815.69; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [120549.27-121074.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [121724.31-122330.60] (NO_IDM_NEEDED)
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 58915.67 (3-candle hold); M15 MSS: Bearish body close shift below 58636.41; POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [58200.68-59118.04] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 57977.77; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [42619.24-42888.36] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 43046.61; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 366.30 (4-candle hold); POI: M15 BULLISH_FVG [366.89-368.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [378.20-381.93] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 372.26; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 16627.10 (5-candle hold); POI: H4 BULLISH_FVG [16512.34-16532.19] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [16581.08-16620.98] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16547.45; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5657.87 (3-candle hold); POI: H4 BULLISH_FVG [5645.92-5658.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5677.56-5686.31] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5648.40; Pure PA: Support-to-Resistance polarity flip @ 5673.71; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)

