# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-29 11:42:13 UTC***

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
- **Instrument**: **`STANDBY`** *(0/15 instruments passed all $100 execution gates)*
- **Directional Bias**: **NEUTRAL_NO_TRADE**
- **Market Regime**: `STANDBY_NO_ACTIONABLE_SETUP`
- **Primary Strategy**: `NONE`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.0 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.00`** | **0.0%** of $100 equity |
| **Required Margin** | `$0.00` | Leverage 1:1000 |
| **Entry Zone** | **`STANDBY (0/15 Actionable Setups)`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`N/A (Standby)`** | 0.00 points distance |
| **Take Profit 1 (TP1)** | **`N/A (Standby)`** | Planned R:R: **N/A (No Active Setup)** |
| **Take Profit 2 (TP2)** | **`N/A (Standby)`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`N/A (Standby)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **N/A (Awaiting Valid Entry)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- STEPINDEX: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 3797.68; awaiting 2-candle hold; POI: H1 BULLISH_OB [3687.89-3796.54] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3786.32-3806.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3800.12; Pure PA: Support-to-Resistance polarity flip @ 3771.96; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 37.19 (5-candle hold); M15 MSS: Bearish body close shift below 36.74; POI: H4 BULLISH_FVG [36.40-36.58] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.53; Pure PA: Support-to-Resistance polarity flip @ 37.52; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: SSL swept at 930634.93 (3-candle hold); POI: H4 BULLISH_IFVG [928912.69-933144.45] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [931366.74-934555.92] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 934022.70; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.30R <= +0.15R)
- 1HZ50V: MACRO_INVALIDATED: Liquidity: P4HL swept at 229539.36 (2-candle hold); POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231413.99-231753.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 231809.32; MACRO_INVALIDATED: BULLISH SL 228401.39 sits beyond H4 invalidation 228873.50

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on 1HZ75V.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 3797.68; awaiting 2-candle hold; POI: H1 BULLISH_OB [3687.89-3796.54] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3786.32-3806.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3800.12; Pure PA: Support-to-Resistance polarity flip @ 3771.96; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 37.19 (5-candle hold); M15 MSS: Bearish body close shift below 36.74; POI: H4 BULLISH_FVG [36.40-36.58] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.53; Pure PA: Support-to-Resistance polarity flip @ 37.52; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 930634.93 (3-candle hold); POI: H4 BULLISH_IFVG [928912.69-933144.45] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [931366.74-934555.92] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 934022.70; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.30R <= +0.15R)
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 229539.36 (2-candle hold); POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231413.99-231753.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 231809.32; MACRO_INVALIDATED: BULLISH SL 228401.39 sits beyond H4 invalidation 228873.50
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9737.07 (2-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=1.70, H4 conf=0.71); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.30R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [3293.04-3305.34] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3452.67-3496.75] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3346.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 1902.79 (2-candle hold); POI: H4 BULLISH_OB [1799.01-1842.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1882.67; Pure PA: Support-to-Resistance polarity flip @ 1935.52; MACRO_INVALIDATED: BULLISH entry zone [1829.20-1834.64] reaches/falls below H4 invalidation 1902.79
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [89075.92-89376.70] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [89567.26-89621.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 89396.31; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H1 BULLISH_BREAKER [120064.99-120844.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [121740.40-121926.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120877.78; Pure PA: Support-to-Resistance polarity flip @ 121926.72
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 541.37 pt SL (x1.50 Jump gap buffer=812.05 pt) risks $8.12 (8.1%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 43001.11; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [43861.37-44844.65] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 43394.08; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [364.37-381.76] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [378.64-379.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 371.60; Pure PA: Support-to-Resistance polarity flip @ 373.19
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [15586.13-15600.14] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15657.46-15810.37] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15657.20; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 12.10 pt SL risks $2.42 (2.4%), exceeding $2.00 hard cap.

