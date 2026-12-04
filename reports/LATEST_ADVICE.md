# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 16:18:09 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 13/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `32` W+L trades (`20W / 12L / 7BE`)
- **Rolling Win Rate**: **62.5%**
- **Profit Factor**: **0.67** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.21**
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
| **Dollar Risk ($)** | **`$1.00`** | **1.0%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`3171.80 - 3180.72`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3209.74`** | 33.48 points distance |
| **Take Profit 1 (TP1)** | **`3092.56`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3042.34`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3133.86 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [3202.95-3248.29] (NO_IDM_NEEDED)
- Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=1.50, H4 conf=0.82)
- k-NN Analogs (k=20): 60.0% win rate, +0.70R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict H4 directional filtering so that long entries are prohibited unless the H4 structure displays an established bullish CHoCH.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [28.27-28.71] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [29.26-29.36] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 28.89; Pure PA: Support-to-Resistance polarity flip @ 29.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [967349.60-974901.14] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [978571.88-980054.78] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.75R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 227909.60 (2-candle hold); POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9667.57 (2-candle hold); POI: M15 BULLISH_BREAKER [9666.33-9671.22] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9666.14-9688.16] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9688.77; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [3038.39-3104.41] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3122.56-3263.54] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3068.85; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2373.90 (2-candle hold); M15 MSS: Bullish body close shift above 2291.71; POI: H4 BULLISH_FVG [2314.81-2343.34] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2327.66; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 90395.85 (2-candle hold); POI: H4 BULLISH_FVG [90339.26-90395.85] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [90524.55-90793.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 90339.26; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=15.0% < 52% or avg_r=-0.47R <= +0.15R)
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 422.82 pt SL (x1.50 Jump gap buffer=634.23 pt) risks $6.34 (6.3%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 74106.43 (2-candle hold); M15 MSS: Bearish body close shift below 74840.37; POI: H4 BULLISH_BREAKER [72109.59-75214.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 73850.43; Pure PA: Support-to-Resistance polarity flip @ 74300.85; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 42295.55 (3-candle hold); POI: H4 BULLISH_BREAKER [41044.34-42094.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42086.52; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 419.70 (2-candle hold); POI: H4 BULLISH_FVG [398.20-403.47] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 414.90; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 15887.54; POI: H4 BULLISH_FVG [15811.08-15902.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [15926.81-15992.75] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15964.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5484.86 (2-candle hold); POI: M15 BULLISH_IFVG [5481.89-5483.94] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [5498.71-5500.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5496.81; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

