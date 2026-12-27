# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-27 12:48:04 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 36/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `83` W+L trades (`49W / 34L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.70** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.72**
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
- JD75: H1_M15_UNALIGNED: Liquidity: PDH swept at 2911.65 (4-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2886.34-2928.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2848.92; Pure PA: Support-to-Resistance polarity flip @ 2914.32; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 42.23 (3-candle hold); POI: H4 BULLISH_FVG [39.89-40.50] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [1002296.10-1002550.51] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [1004231.39-1008674.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1003074.41; Pure PA: Support-to-Resistance polarity flip @ 1008674.69; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: SSL swept at 262570.48 (2-candle hold); POI: H4 BULLISH_FVG [260668.14-265084.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 262980.21; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDH swept at 2911.65 (4-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2886.34-2928.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2848.92; Pure PA: Support-to-Resistance polarity flip @ 2914.32; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 42.23 (3-candle hold); POI: H4 BULLISH_FVG [39.89-40.50] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [1002296.10-1002550.51] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [1004231.39-1008674.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1003074.41; Pure PA: Support-to-Resistance polarity flip @ 1008674.69; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 262570.48 (2-candle hold); POI: H4 BULLISH_FVG [260668.14-265084.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 262980.21; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 12.66 pt SL risks $2.53 (2.5%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 2792.58 (4-candle hold); POI: H4 BULLISH_IFVG [2755.41-2772.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2785.87; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2449.92-2459.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2526.13-2536.85] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2512.23; Pure PA: Support-to-Resistance polarity flip @ 2536.85; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDH swept at 85282.90 (3-candle hold); M15 MSS: Bullish body close shift above 84821.06; POI: H4 BULLISH_OB [84555.87-84869.55] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [85219.78-85237.85] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 85105.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 124931.78 (4-candle hold); POI: H4 BULLISH_FVG [123998.52-124436.34] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [124536.92-124661.01] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 123998.52; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 61295.42 (2-candle hold); POI: H4 BULLISH_IFVG [59952.83-60038.84] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [61459.39-61550.88] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 61457.99; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 42570.76 (3-candle hold); POI: H4 BULLISH_IFVG [42037.28-42377.86] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41856.20-43192.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42278.93; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 349.43 (4-candle hold); POI: H1 BULLISH_OB [340.03-347.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [356.98-371.58] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 348.94; Pure PA: Support-to-Resistance polarity flip @ 356.98; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [15997.33-16062.05] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16107.85-16142.78] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16058.08; Pure PA: Support-to-Resistance polarity flip @ 16086.84; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: PDH swept at 5498.74 (4-candle hold); POI: H4 BULLISH_OB [5438.57-5474.80] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5488.98-5503.56] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5460.66; MACRO_INVALIDATED: BEARISH entry zone [5463.28-5466.60] reaches/exceeds H4 invalidation 5438.57

