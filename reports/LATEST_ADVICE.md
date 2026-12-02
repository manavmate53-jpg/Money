# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 02:27:18 UTC***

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
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.49`** | **1.49%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`3865.66 - 3876.09`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3915.35`** | 49.69 points distance |
| **Take Profit 1 (TP1)** | **`3741.43`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3730.84`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3815.97 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 3874.79 (2-candle hold)
- M15 MSS: Bearish body close shift below 3839.97
- POI: H1 BULLISH_OB [3709.44-3798.45] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 3798.45
- k-NN Analogs (k=20): 65.0% win rate, +1.16R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Reinforce SMC_ICT weighting on JD100 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 51.13 resting in front of Bearish POI
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [960951.07-963153.66] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [965963.19-966941.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 963125.10; Pure PA: Support-to-Resistance polarity flip @ 967180.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 229508.09 (4-candle hold); Liquidity Watch: EQH wicked at 231380.88; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [227491.49-230013.63] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231347.76-231423.43] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Pure PA: Support-to-Resistance polarity flip @ 232172.11; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 9690.96 (4-candle hold); M15 MSS: Bullish body close shift above 9734.29; POI: H4 BULLISH_IFVG [9712.27-9737.88] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9732.30; Pure PA: Support-to-Resistance polarity flip @ 9737.88; MACRO_INVALIDATED: BULLISH SL 9712.35 sits beyond H4 invalidation 9730.81
- **1HZ75V**: RISK_CAP_EXCEEDED: Risk $1.54 exceeds live advisor $1.50 (1.5%) ceiling
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2033.30; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [1935.52-2028.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2047.41-2063.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2017.92; Pure PA: Support-to-Resistance polarity flip @ 2022.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 89863.75 (3-candle hold); POI: H4 BULLISH_BREAKER [89331.57-89639.30] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89731.64-90039.99] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89672.56; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 468.12 pt SL (x1.50 Jump gap buffer=702.18 pt) risks $7.02 (7.0%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_FVG [71912.06-72150.18] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [73352.80-73553.06] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 72369.80; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Hurst/ADX Chop Gate: Blocked entry in RANDOM_WALK_CHOP (H=0.549, ADX=13.3, ER=0.09)
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 376.21 (5-candle hold); POI: H4 BULLISH_IFVG [364.32-370.64] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [384.32-391.01] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 15608.23 (5-candle hold); POI: H4 BULLISH_OB [15662.26-15736.13] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 15806.06; MACRO_INVALIDATED: BULLISH entry zone [15841.48-15850.45] reaches/falls below H4 invalidation 15846.71
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 12.93 pt SL risks $2.59 (2.6%), exceeding $2.00 hard cap.

