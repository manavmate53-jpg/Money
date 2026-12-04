# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 01:26:52 UTC***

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
| **Dollar Risk ($)** | **`$1.21`** | **1.21%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`3322.10 - 3331.53`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3362.51`** | 40.41 points distance |
| **Take Profit 1 (TP1)** | **`3221.07`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3160.46`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3281.69 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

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
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 967349.60; awaiting 2-candle hold; Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [966917.69-970470.94] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 962059.34
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: BSL swept at 230397.23 (2-candle hold); POI: H4 BULLISH_IFVG [225601.23-226264.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Pure PA: Support-to-Resistance polarity flip @ 229031.94; MACRO_INVALIDATED: BEARISH entry zone [232277.95-232632.12] reaches/exceeds H4 invalidation 227761.69
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [9665.58-9667.71] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [9678.59-9678.95] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9688.77; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 3015.55; POI: H1 BULLISH_OB [2962.71-3002.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3015.32-3080.32] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 3006.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2258.64-2299.26] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2313.66-2335.61] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 90039.33 (5-candle hold); POI: H4 BULLISH_FVG [89602.66-89750.15] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 89825.16; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 115997.04; POI: H1 BULLISH_IFVG [115997.04-116372.79] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [116484.49-117639.52] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 117166.23; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; MACRO_INVALIDATED: BULLISH entry zone [115767.89-115874.21] reaches/falls below H4 invalidation 118152.91
- **JD50**: MACRO_INVALIDATED: Liquidity: BSL swept at 74391.12 (4-candle hold); M15 MSS: Bullish body close shift above 73850.43; POI: H1 BULLISH_OB [73125.92-73850.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 74219.65; MACRO_INVALIDATED: BEARISH entry zone [73595.57-73728.84] reaches/exceeds H4 invalidation 72229.39
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 40842.10; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [40180.38-40678.10] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [41044.34-42094.22] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41010.27
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 4.91 pt SL risks $2.46 (2.5%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15743.68-15811.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 15863.65; Pure PA: Support-to-Resistance polarity flip @ 15964.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 5511.50; awaiting 2-candle hold; POI: H4 BEARISH_OB [5529.59-5590.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5529.59; Candlestick Trigger: BULLISH_PIN_BAR

