# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-29 12:03:58 UTC***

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
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: EQH Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.46`** | **1.46%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`3761.21 - 3771.51`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3815.10`** | 48.74 points distance |
| **Take Profit 1 (TP1)** | **`3644.51`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3571.40`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3707.32 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.8 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: EQH swept at 3797.68 (3-candle hold)
- M15 MSS: Bearish body close shift below 3771.63
- POI: H1 BULLISH_OB [3687.89-3796.54] (CLEAR_DIRECT_POI)
- POI: H1 BEARISH_IFVG [3786.32-3806.37] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 3758.47
- Candlestick Trigger: BULLISH_PIN_BAR
- Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.51, H4 conf=0.78)
- k-NN Analogs (k=20): 55.0% win rate, +0.93R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on 1HZ75V.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 36.58; awaiting 2-candle hold; POI: H4 BULLISH_FVG [36.40-36.58] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.53; Pure PA: Support-to-Resistance polarity flip @ 37.52; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [915133.96-922270.70] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [931366.74-934555.92] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 930634.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 229539.36 (2-candle hold); M15 MSS: Bullish body close shift above 230370.22; POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231413.99-231753.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 231809.32; MACRO_INVALIDATED: BULLISH SL 228440.62 sits beyond H4 invalidation 228873.50
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9737.07 (4-candle hold); POI: H4 BULLISH_IFVG [9727.05-9733.93] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3383.75; awaiting 2-candle hold; POI: H4 BULLISH_FVG [3317.45-3377.70] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3452.67-3496.75] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3346.71; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: SSL swept at 1902.79 (4-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1882.67; Pure PA: Support-to-Resistance polarity flip @ 1935.52; MACRO_INVALIDATED: BULLISH SL 1889.50 sits beyond H4 invalidation 1902.79
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [89075.92-89376.70] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [89302.98-89415.55] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89396.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 404.17 pt SL (x1.50 Jump gap buffer=606.25 pt) risks $6.06 (6.1%), exceeding $2.00 hard cap.
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 534.31 pt SL (x1.50 Jump gap buffer=801.46 pt) risks $8.01 (8.0%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [42820.10-43001.11] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 43001.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [364.37-381.76] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [378.64-379.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 371.60; Pure PA: Support-to-Resistance polarity flip @ 373.19
- **BOOM1000**: H1_M15_UNALIGNED: POI: M15 BULLISH_OB [15586.13-15600.14] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15657.46-15810.37] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15648.50
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.89 exceeds live advisor $1.50 (1.5%) ceiling

