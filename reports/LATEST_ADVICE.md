# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 19:48:00 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 12/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `25` W+L trades (`14W / 11L / 7BE`)
- **Rolling Win Rate**: **56.0%**
- **Profit Factor**: **0.40** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.60**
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
| **Recommended Lot Size** | **`2.63 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`29.59 - 29.69`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`29.97`** | 0.38 points distance |
| **Take Profit 1 (TP1)** | **`28.64`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`28.59`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`29.21 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 29.49 (3-candle hold)
- POI: H1 BULLISH_FVG [29.06-29.08] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [29.56-29.89] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 29.16
- Candlestick Trigger: BEARISH_PIN_BAR
- k-NN Analogs (k=20): 70.0% win rate, +1.45R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce minimum hold time before break-even activation on Jump Indices to prevent premature stopouts on minor retracements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [951883.98-956461.18] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [962167.98-962579.30] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 963153.66; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 224394.82 (3-candle hold); POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [225510.20-226264.65] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 226264.65; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9742.35 (4-candle hold); POI: H4 BULLISH_IFVG [9712.27-9737.88] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9732.03-9747.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9734.29; Pure PA: Support-to-Resistance polarity flip @ 9747.54; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2969.55-3026.44] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3122.56-3263.54] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3043.54; Pure PA: Support-to-Resistance polarity flip @ 3096.06; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2115.91 (2-candle hold); POI: H4 BULLISH_FVG [2062.96-2071.64] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2088.74; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [89331.57-89639.30] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [89761.95-89978.33] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 89672.56; Pure PA: Support-to-Resistance polarity flip @ 89734.45
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 117681.26 (4-candle hold); POI: M15 BULLISH_IFVG [117590.58-117663.09] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [118399.26-118838.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 117681.26; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_OB [72109.59-75214.82] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 71883.74
- **R_75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 41947.68 (4-candle hold); POI: H4 BULLISH_IFVG [41246.87-41459.43] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41756.20; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: EQH swept at 382.56 (4-candle hold); POI: H4 BULLISH_IFVG [364.32-370.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [387.92-391.01] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 379.43; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [15957.02-15989.52] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5529.55 (3-candle hold); POI: M15 BULLISH_OB [5527.94-5539.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [5550.53-5565.66] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

