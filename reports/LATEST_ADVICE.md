# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 22:57:15 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 11/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `22` W+L trades (`11W / 11L / 7BE`)
- **Rolling Win Rate**: **50.0%**
- **Profit Factor**: **0.34** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.99**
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3751.58 (2-candle hold); POI: M15 BULLISH_IFVG [3740.62-3766.49] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3775.07-3788.29] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3789.79; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [32.42-33.52] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 30.42; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 968996.10; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [966576.77-966961.20] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [968349.79-968638.81] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 966576.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: MACRO_INVALIDATED: Liquidity: EQH swept at 231380.88 (4-candle hold); POI: H4 BULLISH_IFVG [227491.49-230013.63] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231347.76-231423.43] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 228788.38; Pure PA: Support-to-Resistance polarity flip @ 232172.11; MACRO_INVALIDATED: BEARISH entry zone [230837.27-231149.20] reaches/exceeds H4 invalidation 227991.62

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3751.58 (2-candle hold); POI: M15 BULLISH_IFVG [3740.62-3766.49] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3775.07-3788.29] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3789.79; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [32.42-33.52] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 30.42; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 968996.10; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [966576.77-966961.20] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [968349.79-968638.81] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 966576.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: EQH swept at 231380.88 (4-candle hold); POI: H4 BULLISH_IFVG [227491.49-230013.63] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231347.76-231423.43] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 228788.38; Pure PA: Support-to-Resistance polarity flip @ 232172.11; MACRO_INVALIDATED: BEARISH entry zone [230837.27-231149.20] reaches/exceeds H4 invalidation 227991.62
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9732.30 (4-candle hold); POI: M15 BULLISH_OB [9701.21-9710.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9710.06; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 3026.44; POI: H4 BULLISH_IFVG [3043.54-3056.68] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3082.90-3093.53] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3043.54; Pure PA: Support-to-Resistance polarity flip @ 3093.53; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2076.32 (3-candle hold); POI: H4 BULLISH_BREAKER [1935.52-2028.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2066.97; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [89331.57-89639.30] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89731.64-90039.99] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89672.56; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 119564.36 (2-candle hold); POI: H1 BULLISH_IFVG [119561.20-119608.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 119516.58; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [73141.60-73499.56] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [73352.80-73553.06] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 41667.99 (3-candle hold); M15 MSS: Bullish body close shift above 41875.85; POI: M15 BULLISH_IFVG [42026.91-42149.48] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [42443.78-42886.96] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42443.78; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [364.32-370.64] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [378.64-379.32] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 15668.19 (4-candle hold); POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [15713.30-15752.54] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15713.30; Pure PA: Support-to-Resistance polarity flip @ 15752.54; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 5583.20; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5577.47-5594.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5594.32; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

