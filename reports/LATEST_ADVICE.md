# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 06:57:03 UTC***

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
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.04 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`32.36 - 32.47`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`31.98`** | 0.49 points distance |
| **Take Profit 1 (TP1)** | **`33.69`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`34.04`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`32.96 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: H1_BSL wicked at 32.68; awaiting 2-candle hold
- Structure: Bullish HH/HL structure progression
- POI: H4 BULLISH_IFVG [31.30-32.98] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [33.52-34.58] (IDM_SWEPT_CONFIRMED)
- k-NN Analogs (k=20): 45.0% win rate, +0.45R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict H4/H1 trend alignment filters before taking bullish limit pullbacks on Jump Indices to avoid premature counter-trend scaling.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 4104.22 resting in front of Bearish POI
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 979734.71; awaiting 2-candle hold; POI: H4 BULLISH_OB [958211.43-969476.06] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [980423.98-980534.14] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 973652.61
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [225601.23-226264.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Pure PA: Support-to-Resistance polarity flip @ 229031.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 9701.50; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_BREAKER [9693.53-9705.44] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [9687.41-9710.99] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 9701.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [2962.71-3002.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3015.32-3080.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3028.47
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2253.90; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 1898.4 resting in front of Bullish POI; POI: H4 BEARISH_OB [2299.26-2406.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2224.27
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDH swept at 90127.82 (2-candle hold); POI: H4 BULLISH_BREAKER [89731.64-90039.99] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [90212.81-90339.26] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 90069.49; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [115997.04-116372.79] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [117004.88-117639.52] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 117166.23
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 75471.04 (4-candle hold); POI: H4 BULLISH_BREAKER [72109.59-75214.82] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 74219.65; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [40971.61-41220.96] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [41044.34-42094.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41465.92; Pure PA: Support-to-Resistance polarity flip @ 41387.47; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [398.20-403.47] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [409.95-411.31] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 410.14; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 15926.81 (2-candle hold); POI: H4 BULLISH_FVG [15811.08-15902.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 15902.74; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 5507.57; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5498.71-5509.33] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5529.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

