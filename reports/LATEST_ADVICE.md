# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 23:27:31 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `17` W+L trades (`7W / 10L / 7BE`)
- **Rolling Win Rate**: **41.2%**
- **Profit Factor**: **0.31** (Target: $\ge 1.50$)
- **Max Drawdown**: **6.5%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.47**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`1.88 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.49`** | **1.49%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`33.15 - 33.27`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`33.68`** | 0.53 points distance |
| **Take Profit 1 (TP1)** | **`31.82`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`31.03`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`32.62 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_OB [34.86-36.02] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 60.0% win rate, +1.06R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD10.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3855.86; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3775.07-3802.25] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3889.73-3997.39] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3807.09; Pure PA: Support-to-Resistance polarity flip @ 3889.73; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 952879.05 (3-candle hold); Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 951914.49; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 235505.46 (4-candle hold); POI: H4 BULLISH_IFVG [230959.97-231809.32] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [232751.38-232867.65] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Pure PA: Support-to-Resistance polarity flip @ 231809.32; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 10.93 pt SL risks $2.19 (2.2%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3136.43 (2-candle hold); POI: H1 BULLISH_IFVG [3124.30-3137.25] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3154.29-3155.31] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3136.43; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2020.86 (4-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1964.01-2018.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1997.82; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 189.86 pt SL (x1.50 Jump gap buffer=284.79 pt) risks $2.85 (2.8%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 122039.15 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 119923.31
- **JD50**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [78798.85-79453.24] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 79996.38
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 42179.75 (4-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42526.52; Pure PA: Support-to-Resistance polarity flip @ 42517.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_OB [352.66-358.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 353.87; Pure PA: Support-to-Resistance polarity flip @ 356.86; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 15794.29 (4-candle hold); POI: H4 BULLISH_BREAKER [15657.46-15810.37] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15763.75; Pure PA: Support-to-Resistance polarity flip @ 15812.62; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5691.50 (2-candle hold); POI: H4 BULLISH_IFVG [5654.07-5674.35] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [5683.50-5685.33] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5676.82; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

