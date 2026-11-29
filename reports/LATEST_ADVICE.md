# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-29 11:52:38 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 8/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `2` W+L trades (`0W / 2L / 7BE`)
- **Rolling Win Rate**: **0.0%**
- **Profit Factor**: **0.00** (Target: $\ge 1.50$)
- **Max Drawdown**: **2.2%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$97.82**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: EQH Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.44`** | **1.44%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`3762.00 - 3772.42`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3815.20`** | 47.99 points distance |
| **Take Profit 1 (TP1)** | **`3647.24`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3575.25`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3708.80 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: EQH swept at 3797.68 (2-candle hold)
- M15 MSS: Bearish body close shift below 3771.63
- POI: H1 BULLISH_OB [3687.89-3796.54] (CLEAR_DIRECT_POI)
- POI: H1 BEARISH_IFVG [3786.32-3806.37] (NO_IDM_NEEDED)
- Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- Pure PA: Support-to-Resistance polarity flip @ 3758.47
- Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=19.11, H4 conf=0.78)
- k-NN Analogs (k=20): 45.0% win rate, +0.57R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on 1HZ75V.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 37.19 (5-candle hold); POI: H4 BULLISH_FVG [36.40-36.58] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.53; Pure PA: Support-to-Resistance polarity flip @ 37.52; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2740.66 pt SL risks $13.70 (13.7%), exceeding $2.00 hard cap.
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 229539.36 (3-candle hold); POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231413.99-231753.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 231809.32; MACRO_INVALIDATED: BULLISH SL 228452.85 sits beyond H4 invalidation 228873.50
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9737.07 (3-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.30R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [3293.04-3305.34] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3452.67-3496.75] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3346.71; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [1799.01-1842.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1882.67; Pure PA: Support-to-Resistance polarity flip @ 1935.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 89280.02; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [89075.92-89376.70] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [89567.26-89621.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 89396.31; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 121175.21; awaiting 2-candle hold; POI: H1 BULLISH_BREAKER [120064.99-120844.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [121740.40-121926.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120877.78
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 540.46 pt SL (x1.50 Jump gap buffer=810.69 pt) risks $8.11 (8.1%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [43861.37-44844.65] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 43394.08; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [364.37-381.76] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [378.64-379.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 371.60; Pure PA: Support-to-Resistance polarity flip @ 373.19
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [15586.13-15600.14] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15657.46-15810.37] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15657.20; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 10.66 pt SL risks $2.13 (2.1%), exceeding $2.00 hard cap.

