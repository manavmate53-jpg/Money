# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-03 04:42:30 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 12/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `26` W+L trades (`15W / 11L / 7BE`)
- **Rolling Win Rate**: **57.7%**
- **Profit Factor**: **0.44** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.08**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: H1_BSL Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`1.26 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.49`** | **1.49%** of $100 equity |
| **Required Margin** | `$0.04` | Leverage 1:1000 |
| **Entry Zone** | **`29.40 - 29.51`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`30.19`** | 0.79 points distance |
| **Take Profit 1 (TP1)** | **`27.42`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`26.24`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`28.61 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.7 hours (3 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: H1_BSL swept at 30.46 (4-candle hold)
- POI: M15 BULLISH_IFVG [28.93-28.94] (CLEAR_DIRECT_POI)
- POI: H1 BEARISH_IFVG [29.06-29.08] (NO_IDM_NEEDED)
- Pure PA: Resistance-to-Support polarity flip @ 29.16
- Pure PA: Support-to-Resistance polarity flip @ 29.61
- k-NN Analogs (k=20): 60.0% win rate, +0.90R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine trailing protection activation threshold to allow higher R expansion on strong HTF trend days before locking profit.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3625.91; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 4104.22 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 3678.87
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 971559.63 (2-candle hold); M15 MSS: Bearish body close shift below 969924.81; POI: H4 BULLISH_OB [958531.84-964622.73] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [970579.32-972183.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 967726.80; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [225601.23-226264.65] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 229038.34 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 226264.65; Candlestick Trigger: BEARISH_ENGULFING
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [9687.41-9710.99] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [9714.71-9736.52] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9721.34; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3008.11 (3-candle hold); POI: H4 BULLISH_OB [2969.55-3026.44] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3015.32-3080.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3026.44; Pure PA: Support-to-Resistance polarity flip @ 3062.60; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 26.72 pt SL risks $5.34 (5.3%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 88976.77; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [88559.96-88692.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89245.29-89255.29] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89255.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [118399.26-118838.61] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 118775.22; Pure PA: Support-to-Resistance polarity flip @ 119516.58; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 73130.11; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [72811.24-72919.76] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 72340.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BEARISH_OB [41044.34-42094.22] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 379.30; awaiting 2-candle hold; Liquidity Watch: PDH wicked at 380.61; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 382.24; POI: H1 BULLISH_OB [376.70-382.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [387.92-391.01] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 379.43; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 36.83 pt SL risks $7.37 (7.4%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [5532.61-5557.91] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5565.66-5575.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5550.53

