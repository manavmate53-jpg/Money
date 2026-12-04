# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 16:27:11 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 13/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `33` W+L trades (`20W / 13L / 7BE`)
- **Rolling Win Rate**: **60.6%**
- **Profit Factor**: **0.65** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.88**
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
| **Dollar Risk ($)** | **`$1.06`** | **1.06%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`3221.26 - 3233.06`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3256.66`** | 35.40 points distance |
| **Take Profit 1 (TP1)** | **`3132.76`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3079.66`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3185.86 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: P4HL wicked at 3179.17; awaiting 3-candle hold
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [3202.95-3248.29] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 60.0% win rate, +0.70R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require an M15 candle close confirmation past the inducement level and enforce a minimum ATR buffer of 0.75 on all Jump Index stop-loss placements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [28.27-28.71] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [29.26-29.36] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 28.89; Pure PA: Support-to-Resistance polarity flip @ 29.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 977885.30; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [967349.60-974901.14] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [980054.78-981803.33] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 973652.61; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 52% or avg_r=+0.57R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 227909.60 (2-candle hold); POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Pure PA: Support-to-Resistance polarity flip @ 229031.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9667.57 (2-candle hold); POI: M15 BULLISH_BREAKER [9666.33-9671.22] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9666.14-9688.16] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9679.90; Pure PA: Support-to-Resistance polarity flip @ 9688.77; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3127.42; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [3038.39-3104.41] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3122.56-3263.54] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3087.14; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 2345.78; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 2291.71; POI: H4 BULLISH_FVG [2314.81-2339.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2327.66; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 90395.85 (2-candle hold); POI: H4 BULLISH_FVG [90339.26-90395.85] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [90524.55-90793.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 90339.26; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 431.89 pt SL (x1.50 Jump gap buffer=647.83 pt) risks $6.48 (6.5%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 74106.43 (2-candle hold); M15 MSS: Bearish body close shift below 74840.37; POI: H4 BULLISH_BREAKER [72109.59-75214.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 73850.43; Pure PA: Support-to-Resistance polarity flip @ 74604.22; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 42295.55 (3-candle hold); POI: H4 BULLISH_BREAKER [41044.34-42094.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42086.52; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [402.39-418.64] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 422.32 resting in front of Bearish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 414.90; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 15887.54; POI: H4 BULLISH_FVG [15811.08-15902.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [15926.81-15992.75] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15969.09; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5484.86 (2-candle hold); POI: M15 BULLISH_IFVG [5481.89-5483.94] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [5498.71-5500.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5496.81; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

