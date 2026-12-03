# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-03 01:57:52 UTC***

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
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`1.33 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.04` | Leverage 1:1000 |
| **Entry Zone** | **`29.89 - 30.00`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`30.64`** | 0.75 points distance |
| **Take Profit 1 (TP1)** | **`28.02`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`26.89`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`29.14 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.6 hours (3 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 30.46 (3-candle hold)
- POI: H4 BULLISH_IFVG [29.56-29.89] (NO_IDM_NEEDED)
- Pure PA: Resistance-to-Support polarity flip @ 29.69
- Pure PA: Support-to-Resistance polarity flip @ 29.89
- Candlestick Trigger: BEARISH_PIN_BAR
- k-NN Analogs (k=20): 50.0% win rate, +0.62R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine trailing protection activation threshold to allow higher R expansion on strong HTF trend days before locking profit.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_OB [3877.27-4059.95] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3694.83; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 964490.27; POI: H4 BULLISH_OB [958531.84-964622.73] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 966576.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 224566.07 (4-candle hold); POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [226318.27-226821.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 226264.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 9716.14; awaiting 2-candle hold; Liquidity: P4HH swept at 9734.68 (4-candle hold); POI: H4 BULLISH_IFVG [9712.27-9737.88] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9732.03-9747.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9720.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 3026.44 (2-candle hold); POI: H4 BULLISH_OB [2969.55-3026.44] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3015.32-3080.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3026.44; Pure PA: Support-to-Resistance polarity flip @ 3056.68; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 24.53 pt SL risks $4.91 (4.9%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [89051.50-89109.86] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89245.29-89255.29] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89375.09; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDL swept at 118551.14 (2-candle hold); POI: H4 BULLISH_IFVG [118399.26-118838.61] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 118775.22; Pure PA: Support-to-Resistance polarity flip @ 119015.61; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [72466.43-73313.07] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 72340.36
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 42282.78 (4-candle hold); POI: H1 BULLISH_IFVG [40959.10-41479.70] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [41756.20-43016.63] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41387.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 388.81 (4-candle hold); M15 MSS: Bullish body close shift above 386.41; POI: H1 BULLISH_OB [376.70-382.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [387.92-391.01] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 388.81; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 52.93 pt SL risks $10.59 (10.6%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [5532.61-5557.91] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5565.66-5575.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5550.53; Pure PA: Support-to-Resistance polarity flip @ 5583.20

