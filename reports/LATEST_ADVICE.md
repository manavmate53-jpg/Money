# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 04:42:17 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 13/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `29` W+L trades (`18W / 11L / 7BE`)
- **Rolling Win Rate**: **62.1%**
- **Profit Factor**: **0.65** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.30**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3234.65; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [3447.21-3572.41] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [32.42-33.52] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [33.52-34.58] (IDM_SWEPT_CONFIRMED)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 979734.71 (3-candle hold); POI: H4 BULLISH_OB [958211.43-969476.06] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: BSL swept at 230397.23 (4-candle hold); POI: H4 BULLISH_IFVG [225601.23-226264.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228149.41; Pure PA: Support-to-Resistance polarity flip @ 229031.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict H4/H1 trend alignment filters before taking bullish limit pullbacks on Jump Indices to avoid premature counter-trend scaling.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3234.65; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [3447.21-3572.41] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [32.42-33.52] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [33.52-34.58] (IDM_SWEPT_CONFIRMED)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 979734.71 (3-candle hold); POI: H4 BULLISH_OB [958211.43-969476.06] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 230397.23 (4-candle hold); POI: H4 BULLISH_IFVG [225601.23-226264.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228149.41; Pure PA: Support-to-Resistance polarity flip @ 229031.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [9656.83-9659.84] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9665.58-9666.66] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.30R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 3006.24 (2-candle hold); POI: M15 BULLISH_FVG [3001.87-3010.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3015.32-3080.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3028.47; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2253.90; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [2183.07-2215.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2299.26-2406.87] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2224.27; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 90196.72 (2-candle hold); POI: H4 BULLISH_BREAKER [89731.64-90039.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 90069.49; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 117004.88; awaiting 2-candle hold; POI: H1 BULLISH_FVG [115956.46-116594.14] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [117004.88-117639.52] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 117166.23
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 75471.04 (4-candle hold); POI: H4 BULLISH_BREAKER [72109.59-75214.82] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 74219.65; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [40971.61-41220.96] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41044.34-42094.22] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41387.47; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 418.09 (5-candle hold); POI: H4 BULLISH_IFVG [384.32-391.01] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [402.66-403.47] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 398.20; Pure PA: Support-to-Resistance polarity flip @ 406.61; MACRO_INVALIDATED: BEARISH entry zone [407.68-408.92] reaches/exceeds H4 invalidation 402.72
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 15926.81; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [15811.08-15902.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 15969.09; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5488.69 (2-candle hold); POI: H4 BEARISH_OB [5529.59-5590.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5511.50; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

