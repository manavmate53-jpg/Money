# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-22 23:47:58 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2881.42; awaiting 3-candle hold; Liquidity Watch: EQH wicked at 2900.70; awaiting 3-candle hold; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3010.32 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 27.61 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 29.80; Candlestick Trigger: BEARISH_PIN_BAR
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQL swept at 1021679.96 (3-candle hold); Liquidity Watch: P4HH wicked at 1024168.67; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [1020336.31-1021796.99] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021426.21; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 247923.33 (3-candle hold); M15 MSS: Bearish body close shift below 246360.08; POI: H4 BULLISH_FVG [244652.98-245003.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 242543.63; Pure PA: Support-to-Resistance polarity flip @ 245951.68; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2881.42; awaiting 3-candle hold; Liquidity Watch: EQH wicked at 2900.70; awaiting 3-candle hold; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 3010.32 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2882.28; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 27.61 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 29.80; Candlestick Trigger: BEARISH_PIN_BAR
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 1021679.96 (3-candle hold); Liquidity Watch: P4HH wicked at 1024168.67; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [1020336.31-1021796.99] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021426.21; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 247923.33 (3-candle hold); M15 MSS: Bearish body close shift below 246360.08; POI: H4 BULLISH_FVG [244652.98-245003.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [245209.95-246817.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 242543.63; Pure PA: Support-to-Resistance polarity flip @ 245951.68; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9968.55 (4-candle hold); POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9957.99-9960.54] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2880.19 (3-candle hold); POI: H1 BULLISH_IFVG [2868.22-2887.33] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2953.54 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2885.25; Pure PA: Support-to-Resistance polarity flip @ 2908.41; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: POI: H1 BULLISH_BREAKER [2167.50-2213.14] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2175.23; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (1 H1 bars): Single-candle range spike 3.40x > 3.0x ATR_14
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQH swept at 123741.12 (4-candle hold); POI: H4 BULLISH_OB [120835.43-123090.28] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [123059.21-123917.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 123638.32; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 60838.09 (2-candle hold); POI: H4 BULLISH_IFVG [59930.52-59964.03] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [60938.47-61566.60] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [43837.31-43967.41] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43506.64; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [378.20-381.93] (CLEAR_DIRECT_POI); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.37R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 16052.411 resting in front of Bullish POI; POI: M15 BEARISH_FVG [16986.23-17001.11] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5624.33 (3-candle hold); POI: H4 BULLISH_OB [5608.21-5645.92] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5645.92-5658.67] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5652.34; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)

