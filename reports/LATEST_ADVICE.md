# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-23 01:22:23 UTC***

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
- JD75: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2876.96-2881.42] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 29.80; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 27.61 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [29.51-29.70] (NO_IDM_NEEDED)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 1018553.64; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [1015201.98-1019819.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 1015201.98; Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 247923.33 (5-candle hold); POI: H1 BULLISH_FVG [243963.18-245003.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 247397.74; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; MACRO_INVALIDATED: BEARISH SL 248437.07 sits beyond H4 invalidation 247980.25

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2876.96-2881.42] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 29.80; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 27.61 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [29.51-29.70] (NO_IDM_NEEDED)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 1018553.64; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [1015201.98-1019819.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 1015201.98; Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 247923.33 (5-candle hold); POI: H1 BULLISH_FVG [243963.18-245003.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 247397.74; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; MACRO_INVALIDATED: BEARISH SL 248437.07 sits beyond H4 invalidation 247980.25
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9957.99-9960.54] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2935.16; awaiting 3-candle hold; Liquidity: BSL swept at 2946.17 (4-candle hold); POI: H1 BULLISH_OB [2866.99-2890.53] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2988.98-2997.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2908.61; Pure PA: Support-to-Resistance polarity flip @ 2930.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 2192.05 (2-candle hold); POI: H4 BULLISH_FVG [2175.23-2179.53] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [2196.47-2205.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2175.23; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [86097.93-86413.25] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [86515.95-86835.68] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 86152.45; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQH swept at 123741.12 (2-candle hold); POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [123059.21-123917.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 123059.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 60838.09 (3-candle hold); POI: H4 BULLISH_IFVG [59930.52-59964.03] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [60938.47-61566.60] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 43853.28; awaiting 2-candle hold; POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [43837.31-43967.41] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43853.28
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [356.42-360.64] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.52, H4 conf=0.79); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.34R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 16906.84; POI: H4 BULLISH_FVG [16803.15-16886.42] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [16909.15-16956.35] (NO_IDM_NEEDED); k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5577.10-5615.70] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5645.92-5658.67] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5624.33; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

