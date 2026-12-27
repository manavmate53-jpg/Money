# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-27 19:03:36 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 37/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2881.67; awaiting 3-candle hold; Liquidity: P4HH swept at 2924.64 (4-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2886.34-2928.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2848.92; Pure PA: Support-to-Resistance polarity flip @ 2914.32; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 29.37 resting in front of Bullish POI; Candlestick Trigger: BULLISH_PIN_BAR
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [1004231.39-1008674.69] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 260592.05; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 259141.97; Pure PA: Support-to-Resistance polarity flip @ 262267.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2881.67; awaiting 3-candle hold; Liquidity: P4HH swept at 2924.64 (4-candle hold); POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2886.34-2928.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2848.92; Pure PA: Support-to-Resistance polarity flip @ 2914.32; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 29.37 resting in front of Bullish POI; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [1004231.39-1008674.69] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 260592.05; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 259141.97; Pure PA: Support-to-Resistance polarity flip @ 262267.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 16.62 pt SL risks $3.32 (3.3%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2726.42 (4-candle hold); POI: M15 BULLISH_FVG [2724.81-2734.25] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2759.06-2794.75] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2759.06; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2451.37 (3-candle hold); M15 MSS: Bearish body close shift below 2487.84; POI: H4 BULLISH_IFVG [2449.92-2459.47] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2500.57-2557.78] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2487.84; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 85328.41 resting in front of Bullish POI; POI: H4 BEARISH_FVG [85767.15-85789.36] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85342.48
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQH swept at 123898.80 (2-candle hold); POI: H4 BULLISH_IFVG [121436.03-122479.33] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [123998.52-124223.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 123629.29; Pure PA: Support-to-Resistance polarity flip @ 123702.73; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: EQH swept at 60181.79 (4-candle hold); POI: H4 BULLISH_BREAKER [58408.15-59377.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [60806.02-61183.20] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 59218.06; Pure PA: Support-to-Resistance polarity flip @ 60038.84; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDH swept at 43855.97 (2-candle hold); POI: H4 BULLISH_BREAKER [41856.20-43192.61] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: EQH swept at 351.76 (4-candle hold); POI: H1 BULLISH_OB [343.11-347.98] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [356.98-371.58] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 348.94; Pure PA: Support-to-Resistance polarity flip @ 350.23; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 16238.51 (3-candle hold); POI: H4 BULLISH_IFVG [16134.03-16186.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16214.81-16294.12] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16176.80; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: P4HL swept at 5449.65 (4-candle hold); POI: H1 BULLISH_OB [5426.47-5458.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5479.75-5511.20] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5459.58; MACRO_INVALIDATED: BULLISH entry zone [5455.86-5458.74] reaches/falls below H4 invalidation 5520.45

