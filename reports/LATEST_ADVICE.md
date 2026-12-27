# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-27 08:07:45 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2947.05-2982.41] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 42.21 (4-candle hold); POI: H4 BULLISH_FVG [39.89-40.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [41.64-41.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 40.10; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [997371.88-999115.26] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 1003074.41 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 998192.81; Pure PA: Support-to-Resistance polarity flip @ 998722.91; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [260668.14-265084.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 265084.91; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2947.05-2982.41] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 42.21 (4-candle hold); POI: H4 BULLISH_FVG [39.89-40.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [41.64-41.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 40.10; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [997371.88-999115.26] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 1003074.41 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 998192.81; Pure PA: Support-to-Resistance polarity flip @ 998722.91; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [260668.14-265084.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 265084.91; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [9862.15-9867.34] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [9865.83-9885.24] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2778.29; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2755.41-2772.66] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2954.62 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2765.15; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2471.71; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2449.92-2459.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2477.01-2482.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2482.47; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 84539.00; awaiting 3-candle hold; POI: H4 BEARISH_FVG [84869.55-85105.18] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [123503.17-123800.77] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 123629.29
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 541.99 pt SL (x1.50 Jump gap buffer=812.98 pt) risks $8.13 (8.1%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 41831.40 (3-candle hold); POI: H4 BULLISH_FVG [41259.46-42043.81] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41856.20-43192.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42037.28; Pure PA: Support-to-Resistance polarity flip @ 42225.82; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: MACRO_INVALIDATED: Liquidity Watch: P4HL wicked at 344.42; awaiting 2-candle hold; Liquidity: EQH swept at 345.47 (2-candle hold); POI: H1 BULLISH_OB [340.03-347.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [356.98-371.58] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 350.23; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [349.43-350.37] reaches/exceeds H4 invalidation 349.43
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 16026.36 (4-candle hold); POI: H4 BULLISH_FVG [15997.33-16031.60] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [15997.33-16062.05] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16086.84; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [5438.57-5474.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5521.69-5545.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5500.13

