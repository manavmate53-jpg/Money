# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-03 22:53:15 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3337.63 (2-candle hold); POI: H4 BEARISH_OB [3447.21-3572.41] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 30.66; awaiting 2-candle hold; POI: H1 BULLISH_BREAKER [30.10-30.47] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [32.42-33.52] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 30.28; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 958211.43 (3-candle hold); POI: H1 BULLISH_IFVG [958763.73-960540.03] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [958531.84-964622.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 962059.34; Pure PA: Support-to-Resistance polarity flip @ 962495.18; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 227675.19; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [225601.23-226264.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 227518.95; Pure PA: Support-to-Resistance polarity flip @ 229467.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict H4/H1 trend alignment filters before taking bullish limit pullbacks on Jump Indices to avoid premature counter-trend scaling.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3337.63 (2-candle hold); POI: H4 BEARISH_OB [3447.21-3572.41] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 30.66; awaiting 2-candle hold; POI: H1 BULLISH_BREAKER [30.10-30.47] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [32.42-33.52] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 30.28; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 958211.43 (3-candle hold); POI: H1 BULLISH_IFVG [958763.73-960540.03] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [958531.84-964622.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 962059.34; Pure PA: Support-to-Resistance polarity flip @ 962495.18; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 227675.19; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [225601.23-226264.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 227518.95; Pure PA: Support-to-Resistance polarity flip @ 229467.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_FVG [9665.27-9665.54] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [9669.85-9671.02] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9687.72; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 3028.47 (2-candle hold); Liquidity: P4HH swept at 3060.59 (4-candle hold); POI: H1 BULLISH_IFVG [3013.63-3035.31] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3015.32-3080.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3028.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2388.81 (5-candle hold); POI: H4 BULLISH_FVG [2258.64-2299.26] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [2345.78-2371.94] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 89925.04 (3-candle hold); POI: H4 BULLISH_FVG [89602.66-89750.15] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [89808.00-89904.46] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 89598.34; Pure PA: Support-to-Resistance polarity flip @ 89734.45; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 119198.79 resting in front of Bearish POI; Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- **JD50**: H1_M15_UNALIGNED: Liquidity: BSL swept at 73828.27 (4-candle hold); POI: H1 BULLISH_FVG [72860.13-73039.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 73440.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [40840.20-40843.05] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41044.34-42094.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40842.10; Pure PA: Support-to-Resistance polarity flip @ 41387.47; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 415.08 (2-candle hold); POI: H4 BULLISH_FVG [398.20-403.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 410.14; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 16005.25; POI: H4 BULLISH_IFVG [15957.02-15989.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 15992.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: POI: M15 BULLISH_FVG [5516.18-5519.91] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 5529.59; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

