# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 02:32:52 UTC***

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
| **Dollar Risk ($)** | **`$1.48`** | **1.48%** of $100 equity |
| **Required Margin** | `$0.16` | Leverage 1:1000 |
| **Entry Zone** | **`3127.56 - 3134.49`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3157.25`** | 29.69 points distance |
| **Take Profit 1 (TP1)** | **`3053.34`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2996.99`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3097.87 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 3120.41 (4-candle hold)
- POI: H4 BULLISH_IFVG [3082.90-3093.53] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [3154.29-3155.31] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 3092.79
- Pure PA: Support-to-Resistance polarity flip @ 3136.43
- k-NN Analogs (k=20): 60.0% win rate, +0.99R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Reinforce SMC_ICT weighting on JD100 during current regime.*

### Next Best Backup Setup (Different Bucket — `JUMP_FAMILY`)
| Symbol | Bias | Entry Mode | Lot | Risk | Entry Zone | SL | TP1 | R:R |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `JD75` | BEARISH | `LIMIT_PULLBACK` | 0.01 | $1.07 | 3843.29 - 3853.32 | 3914.91 | 3664.24 | 1:2.5 |


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 51.13 resting in front of Bearish POI
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [960951.07-963153.66] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [965963.19-966941.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 966576.77; Pure PA: Support-to-Resistance polarity flip @ 967180.00; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 231064.45; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [230959.97-231809.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [231966.58-232026.31] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Pure PA: Support-to-Resistance polarity flip @ 233939.83; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 9690.96 (4-candle hold); M15 MSS: Bullish body close shift above 9734.29; POI: H4 BULLISH_IFVG [9712.27-9737.88] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9732.30; Pure PA: Support-to-Resistance polarity flip @ 9737.88; MACRO_INVALIDATED: BULLISH SL 9714.83 sits beyond H4 invalidation 9730.81
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2033.30 (2-candle hold); POI: H4 BULLISH_BREAKER [1935.52-2028.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2047.41-2063.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2017.92; Pure PA: Support-to-Resistance polarity flip @ 2022.52; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 145.16 pt SL (x1.50 Jump gap buffer=217.74 pt) risks $2.18 (2.2%), exceeding $2.00 hard cap.
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 460.69 pt SL (x1.50 Jump gap buffer=691.03 pt) risks $6.91 (6.9%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 72336.62; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [71912.06-72336.62] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [73352.80-73553.06] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 72369.80; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Hurst/ADX Chop Gate: Blocked entry in RANDOM_WALK_CHOP (H=0.549, ADX=13.3, ER=0.07)
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 376.21 (5-candle hold); POI: H4 BULLISH_IFVG [364.32-370.64] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [384.32-391.01] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 15608.23 (5-candle hold); POI: H4 BULLISH_OB [15662.26-15736.13] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 15927.764 resting in front of Bearish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 15806.06; MACRO_INVALIDATED: BULLISH entry zone [15842.14-15850.65] reaches/falls below H4 invalidation 15846.71
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_FVG [5537.44-5542.34] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5571.18-5583.20] (NO_IDM_NEEDED); k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)

