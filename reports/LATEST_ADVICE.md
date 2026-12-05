# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-05 06:47:11 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 14/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `34` W+L trades (`21W / 13L / 7BE`)
- **Rolling Win Rate**: **61.8%**
- **Profit Factor**: **0.66** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.04**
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
- JD75: MACRO_INVALIDATED: Liquidity: P4HH swept at 3255.81 (3-candle hold); POI: H1 BULLISH_OB [3179.29-3255.81] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3220.84-3293.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3222.07; Pure PA: Support-to-Resistance polarity flip @ 3291.35; Candlestick Trigger: BEARISH_ENGULFING; MACRO_INVALIDATED: BEARISH SL 3290.70 sits beyond H4 invalidation 3286.93
- JD100: H1_M15_UNALIGNED: Liquidity: PDL swept at 28.27 (2-candle hold); POI: H1 BULLISH_IFVG [27.77-28.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [28.64-29.17] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 966158.07 (2-candle hold); POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 968739.41; Pure PA: Support-to-Resistance polarity flip @ 968423.63; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: BSL swept at 230625.47 (4-candle hold); POI: M15 BULLISH_OB [229014.72-229731.75] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_FVG [230113.29-230272.53] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 230574.97; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Require a minimum hold duration or a higher initial R:R threshold before activating aggressive breakeven ratcheting to prevent clipping winning trades at 0.25R.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: P4HH swept at 3255.81 (3-candle hold); POI: H1 BULLISH_OB [3179.29-3255.81] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3220.84-3293.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3222.07; Pure PA: Support-to-Resistance polarity flip @ 3291.35; Candlestick Trigger: BEARISH_ENGULFING; MACRO_INVALIDATED: BEARISH SL 3290.70 sits beyond H4 invalidation 3286.93
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 28.27 (2-candle hold); POI: H1 BULLISH_IFVG [27.77-28.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [28.64-29.17] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 966158.07 (2-candle hold); POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 968739.41; Pure PA: Support-to-Resistance polarity flip @ 968423.63; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 230625.47 (4-candle hold); POI: M15 BULLISH_OB [229014.72-229731.75] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_FVG [230113.29-230272.53] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 230574.97; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9670.44 (2-candle hold); M15 MSS: Bullish body close shift above 9671.96; POI: H1 BULLISH_IFVG [9671.96-9674.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9690.90-9690.96] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9688.77; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 3041.84 (2-candle hold); POI: H4 BEARISH_IFVG [3038.39-3053.41] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3030.05; Pure PA: Support-to-Resistance polarity flip @ 3028.53; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=45.0% < 52% or avg_r=+0.57R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2183.07; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDH swept at 90339.26 (2-candle hold); POI: H4 BULLISH_BREAKER [89731.64-90039.99] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [90339.26-90395.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 90069.49; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [116560.32-116909.79] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 118342.25 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 117087.05; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [74068.87-74300.85] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 72635.45; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 41279.63 (4-candle hold); POI: H1 BULLISH_IFVG [41209.91-41213.76] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 41234.41; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 436.97 (3-candle hold); POI: H4 BULLISH_IFVG [402.39-418.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [440.48-441.86] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 428.44; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 16078.75; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [15926.81-15992.75] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [16078.75-16085.76] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16021.38; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5525.10 (4-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 5525.10; Pure PA: Support-to-Resistance polarity flip @ 5529.59; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

