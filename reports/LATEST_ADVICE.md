# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-30 12:27:55 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 39/30)`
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
- JD75: MACRO_INVALIDATED: Liquidity: PDH swept at 2848.64 (3-candle hold); POI: H4 BULLISH_FVG [2758.27-2816.44] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2797.44; MACRO_INVALIDATED: BEARISH entry zone [2827.80-2838.68] reaches/exceeds H4 invalidation 2726.26
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [52.32-54.45] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_ENGULFING
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: SSL swept at 978974.09 (2-candle hold); POI: M15 BULLISH_OB [976402.71-978297.70] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [985176.42-988933.15] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 980028.58; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 270299.42; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: PDH swept at 2848.64 (3-candle hold); POI: H4 BULLISH_FVG [2758.27-2816.44] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2797.44; MACRO_INVALIDATED: BEARISH entry zone [2827.80-2838.68] reaches/exceeds H4 invalidation 2726.26
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [52.32-54.45] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_ENGULFING
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 978974.09 (2-candle hold); POI: M15 BULLISH_OB [976402.71-978297.70] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [985176.42-988933.15] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 980028.58; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 270299.42; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 9814.38; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 9983.61 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 9814.38
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2689.98; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2650.50-2681.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2668.84-2691.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2668.84; Pure PA: Support-to-Resistance polarity flip @ 2695.19; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2494.95 (4-candle hold); M15 MSS: Bullish body close shift above 2527.94; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2561.67-2577.58] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2560.69; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQH swept at 85611.76 (4-candle hold); POI: H4 BULLISH_FVG [85400.83-85421.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [85719.07-85865.41] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85400.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQL swept at 119351.33 (3-candle hold); Liquidity Watch: EQH wicked at 119572.03; awaiting 2-candle hold; POI: H1 BULLISH_OB [118096.13-119093.83] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [119585.17-119621.75] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 119361.32; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 65320.71 (2-candle hold); POI: H4 BULLISH_FVG [64056.81-64661.55] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [64912.00-65320.71] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 64056.81; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 42883.56 (4-candle hold); POI: H4 BULLISH_BREAKER [41856.20-43192.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43474.79; Pure PA: Support-to-Resistance polarity flip @ 43919.40; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [322.27-323.40] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [326.52-331.36] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 322.92; Pure PA: Support-to-Resistance polarity flip @ 324.05; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 16166.79 (3-candle hold); POI: H4 BULLISH_IFVG [16186.48-16187.24] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [5414.82-5453.91] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [5438.57-5474.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5443.73; Pure PA: Support-to-Resistance polarity flip @ 5475.08; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

