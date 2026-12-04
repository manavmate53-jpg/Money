# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 01:57:13 UTC***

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
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.17`** | **1.17%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`3334.32 - 3343.43`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3373.37`** | 39.05 points distance |
| **Take Profit 1 (TP1)** | **`3236.70`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3178.12`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3295.27 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_OB [3447.21-3572.41] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 3337.63
- k-NN Analogs (k=20): 65.0% win rate, +1.31R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict H4/H1 trend alignment filters before taking bullish limit pullbacks on Jump Indices to avoid premature counter-trend scaling.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [30.33-31.15] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [32.42-33.52] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- **1HZ25V**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [966917.69-970470.94] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 967726.80; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: BSL swept at 230397.23 (4-candle hold); POI: H4 BULLISH_IFVG [225601.23-226264.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Pure PA: Support-to-Resistance polarity flip @ 229031.94; MACRO_INVALIDATED: BEARISH entry zone [232286.25-232623.81] reaches/exceeds H4 invalidation 227761.69
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9671.02 (2-candle hold); M15 MSS: Bullish body close shift above 9669.85; POI: H1 BULLISH_IFVG [9669.85-9671.02] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [9687.41-9710.99] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9688.77; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3010.75; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [2962.71-3002.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3015.32-3080.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3028.47; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 29.75 pt SL risks $5.95 (6.0%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 89750.15; awaiting 2-candle hold; Liquidity: BSL swept at 89825.16 (2-candle hold); POI: H4 BULLISH_FVG [89602.66-89750.15] (NO_IDM_NEEDED); POI: M15 BEARISH_BREAKER [89788.86-89856.67] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 89598.34; Pure PA: Support-to-Resistance polarity flip @ 89805.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: MACRO_INVALIDATED: Liquidity Watch: H1_SSL wicked at 116767.40; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [116623.20-116767.40] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [117004.88-117639.52] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 117166.23; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; MACRO_INVALIDATED: BULLISH entry zone [116365.45-116477.97] reaches/falls below H4 invalidation 118152.91
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [72109.59-75214.82] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 40554.31 (2-candle hold); Liquidity: BSL swept at 40842.10 (3-candle hold); POI: H1 BULLISH_IFVG [40180.38-40678.10] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [41044.34-42094.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40842.10; Pure PA: Support-to-Resistance polarity flip @ 41010.27; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 418.09 (2-candle hold); POI: H4 BULLISH_FVG [398.20-403.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 414.63; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15743.68-15811.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 15863.65; Pure PA: Support-to-Resistance polarity flip @ 15902.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5511.50 (3-candle hold); POI: M15 BULLISH_FVG [5515.42-5517.86] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5529.59; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

