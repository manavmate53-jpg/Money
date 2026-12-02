# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 03:12:37 UTC***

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
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.47`** | **1.47%** of $100 equity |
| **Required Margin** | `$0.16` | Leverage 1:1000 |
| **Entry Zone** | **`3128.52 - 3135.36`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3157.85`** | 29.33 points distance |
| **Take Profit 1 (TP1)** | **`3055.20`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2996.99`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3099.19 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BULLISH_IFVG [3082.90-3093.53] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [3154.29-3155.31] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 3092.79
- Pure PA: Support-to-Resistance polarity flip @ 3136.43
- k-NN Analogs (k=20): 55.0% win rate, +0.81R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Reinforce SMC_ICT weighting on JD100 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 3863.89 (4-candle hold); M15 MSS: Bearish body close shift below 3839.97; POI: H1 BULLISH_IFVG [3809.42-3820.40] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3798.45; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 51.13 resting in front of Bearish POI
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 964770.95; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [960951.07-963153.66] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [965615.88-965999.98] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 966576.77; Pure PA: Support-to-Resistance polarity flip @ 967180.00; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 232103.85 (3-candle hold); Liquidity Watch: P4HH wicked at 232995.96; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 231942.20; POI: H4 BULLISH_IFVG [230959.97-231809.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [232995.96-233939.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Pure PA: Support-to-Resistance polarity flip @ 233939.83; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 9734.33; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [9687.41-9710.99] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9737.88; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 2034.30; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [1935.52-2028.89] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [2026.74-2047.41] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2017.92; Pure PA: Support-to-Resistance polarity flip @ 2022.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 89908.85; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [89331.57-89639.30] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89731.64-90039.99] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89672.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 438.72 pt SL (x1.50 Jump gap buffer=658.08 pt) risks $6.58 (6.6%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 72336.62; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [71912.06-72336.62] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [73352.80-73553.06] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Hurst/ADX Chop Gate: Blocked entry in RANDOM_WALK_CHOP (H=0.532, ADX=13.0, ER=0.05)
- **R_100**: RISK_CAP_EXCEEDED: Risk $1.94 exceeds live advisor $1.50 (1.5%) ceiling
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 15839.50; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15839.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [5533.43-5547.20] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5571.18-5583.20] (NO_IDM_NEEDED); k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)

