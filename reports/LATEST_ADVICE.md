# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 11:42:40 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `13` W+L trades (`5W / 8L / 7BE`)
- **Rolling Win Rate**: **38.5%**
- **Profit Factor**: **0.33** (Target: $\ge 1.50$)
- **Max Drawdown**: **5.2%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.82**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: EQH Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.01 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.75`** | **0.75%** of $100 equity |
| **Required Margin** | `$0.04` | Leverage 1:1000 |
| **Entry Zone** | **`3776.90 - 3788.58`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3826.94`** | 50.04 points distance |
| **Take Profit 1 (TP1)** | **`3651.80`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3576.74`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3726.86 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: EQH swept at 3797.68 (3-candle hold)
- POI: H1 BULLISH_OB [3687.89-3796.54] (IDM_SWEPT_CONFIRMED)
- POI: H4 BEARISH_OB [3889.73-3997.39] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 3776.25
- Candlestick Trigger: BEARISH_ENGULFING
- k-NN Analogs (k=20): 50.0% win rate, +0.75R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD100.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [35.62-35.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [36.35-36.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 34.92; Pure PA: Support-to-Resistance polarity flip @ 36.47; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [943731.50-944751.26] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 945964.61; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 229994.82 (2-candle hold); POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231413.99-231753.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228788.38; Pure PA: Support-to-Resistance polarity flip @ 228953.21; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [231338.66-231659.06] reaches/exceeds H4 invalidation 224762.01
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9720.87-9732.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9723.71; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3196.79; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [3199.87-3228.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3228.68-3293.53] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3227.20
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: SSL swept at 1914.66 (2-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1923.44-1925.93] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1931.45; MACRO_INVALIDATED: BULLISH entry zone [1905.91-1911.37] reaches/falls below H4 invalidation 1931.45
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 88925.55; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89075.92-89376.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89151.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 752.82 pt SL (x1.50 Jump gap buffer=1129.23 pt) risks $11.29 (11.3%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [79648.63-80088.58] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 80389.53; Pure PA: Support-to-Resistance polarity flip @ 81176.92
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 42241.66 (4-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 42517.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [347.64-351.26] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 356.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [15688.18-15730.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15763.75; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [5654.07-5674.35] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5671.94-5689.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5676.82

