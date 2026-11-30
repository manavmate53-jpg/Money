# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 11:57:14 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `13` W+L trades (`5W / 8L / 7BE`)
- **Rolling Win Rate**: **38.5%**
- **Profit Factor**: **0.33** (Target: $\ge 1.50$)
- **Max Drawdown**: **5.2%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.82**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: EQH Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.01 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.16`** | **1.16%** of $100 equity |
| **Required Margin** | `$0.04` | Leverage 1:1000 |
| **Entry Zone** | **`3741.25 - 3752.42`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3818.26`** | 77.01 points distance |
| **Take Profit 1 (TP1)** | **`3548.72`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3433.21`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3664.24 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.3 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: EQH swept at 3797.68 (4-candle hold)
- POI: H1 BULLISH_IFVG [3712.81-3734.75] (IDM_SWEPT_CONFIRMED)
- POI: H4 BEARISH_OB [3889.73-3997.39] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 3776.25
- Candlestick Trigger: BEARISH_ENGULFING
- k-NN Analogs (k=20): 55.0% win rate, +0.93R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD100.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [34.92-35.51] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [36.35-36.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 34.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [943731.50-944751.26] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 945964.61; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [227491.49-230013.63] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [231413.99-231753.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228788.38; Pure PA: Support-to-Resistance polarity flip @ 231809.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9708.74 (4-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9720.87-9732.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9723.71; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3196.79 (2-candle hold); POI: H1 BULLISH_IFVG [3199.87-3228.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3228.68-3293.53] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3227.20; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 1930.32; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [1943.46-1971.75] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1931.45; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [89331.57-89639.30] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88925.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 120684.27 (2-candle hold); Liquidity: BSL swept at 121175.21 (4-candle hold); POI: H1 BULLISH_BREAKER [120064.99-120844.58] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [121312.04-121985.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 121116.75; Pure PA: Support-to-Resistance polarity flip @ 121118.46; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 81176.92; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [80569.04-81176.92] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 81662.86
- **R_75**: MACRO_INVALIDATED: Liquidity: PDL swept at 42241.66 (4-candle hold); POI: H4 BULLISH_OB [40024.52-40766.98] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 42517.65; MACRO_INVALIDATED: BULLISH entry zone [42107.90-42205.18] reaches/falls below H4 invalidation 43648.61
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [347.64-351.26] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 351.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [15688.18-15730.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15763.75; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [5654.07-5674.35] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5671.94-5689.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5676.82; Candlestick Trigger: BEARISH_PIN_BAR

