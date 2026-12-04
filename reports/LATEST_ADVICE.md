# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 15:52:57 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 13/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `32` W+L trades (`20W / 12L / 7BE`)
- **Rolling Win Rate**: **62.5%**
- **Profit Factor**: **0.67** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.21**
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [3176.80-3220.84] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3295.98-3330.80] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [29.13-29.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [31.15-34.04] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 28.89; Pure PA: Support-to-Resistance polarity flip @ 29.54; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 974314.58 (4-candle hold); POI: H4 BULLISH_OB [958211.43-969476.06] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [976653.88-978075.77] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 973652.61; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 231465.69 (3-candle hold); M15 MSS: Bearish body close shift below 228947.68; POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Pure PA: Support-to-Resistance polarity flip @ 228572.32; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict H4 directional filtering so that long entries are prohibited unless the H4 structure displays an established bullish CHoCH.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [3176.80-3220.84] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3295.98-3330.80] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [29.13-29.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [31.15-34.04] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 28.89; Pure PA: Support-to-Resistance polarity flip @ 29.54; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 974314.58 (4-candle hold); POI: H4 BULLISH_OB [958211.43-969476.06] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [976653.88-978075.77] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 973652.61; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 231465.69 (3-candle hold); M15 MSS: Bearish body close shift below 228947.68; POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Pure PA: Support-to-Resistance polarity flip @ 228572.32; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [9654.82-9667.40] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [9666.14-9688.16] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2978.50-3033.79] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3122.56-3263.54] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3076.64; MACRO_INVALIDATED: BEARISH entry zone [3189.67-3196.43] reaches/exceeds H4 invalidation 3082.58
- **1HZ100V**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 2291.71; POI: H1 BULLISH_IFVG [2356.06-2358.43] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2327.66; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 90686.93 (2-candle hold); POI: H4 BULLISH_FVG [90339.26-90432.13] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [90516.64-90654.23] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 90339.26; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [115707.51-116270.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [117004.88-117639.52] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 117166.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 74391.12 (3-candle hold); M15 MSS: Bearish body close shift below 74840.37; POI: H4 BULLISH_BREAKER [72109.59-75214.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 73850.43; Pure PA: Support-to-Resistance polarity flip @ 74604.22; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42175.87 (3-candle hold); POI: H4 BULLISH_BREAKER [41044.34-42094.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 41703.52; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [398.20-403.47] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 422.32 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 414.90
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 15852.44 (4-candle hold); M15 MSS: Bullish body close shift above 15887.54; POI: H4 BULLISH_FVG [15811.08-15902.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [15926.81-15992.75] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15969.09; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 5477.57 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [5498.71-5500.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5496.81; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.00, H4 conf=0.76); k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=15.0% < 52% or avg_r=-0.47R <= +0.15R)

