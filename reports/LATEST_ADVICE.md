# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 03:22:36 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 11/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `23` W+L trades (`12W / 11L / 7BE`)
- **Rolling Win Rate**: **52.2%**
- **Profit Factor**: **0.35** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.13**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3875.26 (2-candle hold); POI: H1 BULLISH_IFVG [3809.42-3820.40] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3798.45; Pure PA: Support-to-Resistance polarity flip @ 3802.25; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 51.13 resting in front of Bearish POI
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [960951.07-963153.66] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [965615.88-965999.98] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 963125.10; Pure PA: Support-to-Resistance polarity flip @ 967180.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQL swept at 232103.85 (4-candle hold); Liquidity: P4HH swept at 232995.96 (2-candle hold); M15 MSS: Bullish body close shift above 231942.20; POI: H4 BULLISH_IFVG [230959.97-231809.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [232995.96-233939.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Pure PA: Support-to-Resistance polarity flip @ 233939.83; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.11R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Reinforce SMC_ICT weighting on JD100 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3875.26 (2-candle hold); POI: H1 BULLISH_IFVG [3809.42-3820.40] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3798.45; Pure PA: Support-to-Resistance polarity flip @ 3802.25; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 51.13 resting in front of Bearish POI
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [960951.07-963153.66] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [965615.88-965999.98] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 963125.10; Pure PA: Support-to-Resistance polarity flip @ 967180.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 232103.85 (4-candle hold); Liquidity: P4HH swept at 232995.96 (2-candle hold); M15 MSS: Bullish body close shift above 231942.20; POI: H4 BULLISH_IFVG [230959.97-231809.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [232995.96-233939.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Pure PA: Support-to-Resistance polarity flip @ 233939.83; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.11R <= +0.15R)
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 9734.33 (2-candle hold); POI: H1 BULLISH_OB [9687.41-9710.99] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9737.88; Candlestick Trigger: BEARISH_ENGULFING; MACRO_INVALIDATED: BEARISH entry zone [9727.97-9731.10] reaches/exceeds H4 invalidation 9730.81
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3082.90-3093.53] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3154.29-3155.31] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3092.79; Pure PA: Support-to-Resistance polarity flip @ 3136.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [1935.52-2028.89] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [2026.74-2047.41] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2038.96; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 89908.85 (2-candle hold); POI: H4 BULLISH_BREAKER [89331.57-89639.30] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89731.64-90039.99] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89672.56; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 428.29 pt SL (x1.50 Jump gap buffer=642.43 pt) risks $6.42 (6.4%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 72336.62 (2-candle hold); POI: H1 BULLISH_IFVG [71912.06-72336.62] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [73352.80-73553.06] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Hurst/ADX Chop Gate: Blocked entry in RANDOM_WALK_CHOP (H=0.532, ADX=12.6, ER=0.07)
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 4.01 pt SL risks $2.00 (2.0%), exceeding $2.00 hard cap.
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: BSL swept at 15839.50 (2-candle hold); POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15806.06; Pure PA: Support-to-Resistance polarity flip @ 15812.62; MACRO_INVALIDATED: BEARISH SL 15864.35 sits beyond H4 invalidation 15846.71
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [5550.85-5553.77] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5571.18-5583.20] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)

