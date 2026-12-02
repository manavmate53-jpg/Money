# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 03:07:21 UTC***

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
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.41`** | **1.41%** of $100 equity |
| **Required Margin** | `$0.16` | Leverage 1:1000 |
| **Entry Zone** | **`3127.74 - 3134.31`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3155.90`** | 28.16 points distance |
| **Take Profit 1 (TP1)** | **`3057.34`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3056.68`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3099.58 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 3120.41 (4-candle hold)
- POI: H4 BULLISH_IFVG [3082.90-3093.53] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [3154.29-3155.31] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 3092.79
- Pure PA: Support-to-Resistance polarity flip @ 3136.43
- k-NN Analogs (k=20): 50.0% win rate, +0.74R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Reinforce SMC_ICT weighting on JD100 during current regime.*

### Next Best Backup Setup (Different Bucket — `JUMP_FAMILY`)
| Symbol | Bias | Entry Mode | Lot | Risk | Entry Zone | SL | TP1 | R:R |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `JD75` | BEARISH | `LIMIT_PULLBACK` | 0.02 | $1.21 | 3850.28 - 3859.71 | 3890.72 | 3749.18 | 1:2.5 |


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 51.13 resting in front of Bearish POI
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 964770.95; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [960951.07-963153.66] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [965488.33-965999.98] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 966576.77; Pure PA: Support-to-Resistance polarity flip @ 967180.00; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 232103.85 (3-candle hold); M15 MSS: Bullish body close shift above 231942.20; POI: H4 BULLISH_IFVG [230959.97-231809.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [232995.96-233939.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Pure PA: Support-to-Resistance polarity flip @ 233939.83; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 9734.33; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_BREAKER [9714.80-9733.97] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9734.29; Pure PA: Support-to-Resistance polarity flip @ 9737.88; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 2034.30; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [1935.52-2028.89] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [2026.74-2047.41] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2017.92; Pure PA: Support-to-Resistance polarity flip @ 2022.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 155.22 pt SL (x1.50 Jump gap buffer=232.83 pt) risks $2.33 (2.3%), exceeding $2.00 hard cap.
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 438.72 pt SL (x1.50 Jump gap buffer=658.08 pt) risks $6.58 (6.6%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 72336.62; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [71912.06-72336.62] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [73352.80-73553.06] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Hurst/ADX Chop Gate: Blocked entry in RANDOM_WALK_CHOP (H=0.532, ADX=13.3, ER=0.02)
- **R_100**: RISK_CAP_EXCEEDED: Risk $1.90 exceeds live advisor $1.50 (1.5%) ceiling
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 15839.50; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15839.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 12.23 pt SL risks $2.45 (2.4%), exceeding $2.00 hard cap.

