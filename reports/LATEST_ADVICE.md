# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-25 17:57:43 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 34/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2764.21; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2777.92-2788.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2813.73-2859.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2778.94; Pure PA: Support-to-Resistance polarity flip @ 2793.13; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 36.60; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [34.14-35.73] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [36.60-36.92] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1026523.14 (4-candle hold); POI: H4 BULLISH_FVG [1018412.14-1020750.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1024978.95; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 257788.62 (5-candle hold); POI: H4 BULLISH_IFVG [251475.88-252828.96] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 253762.87; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2764.21; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2777.92-2788.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2813.73-2859.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2778.94; Pure PA: Support-to-Resistance polarity flip @ 2793.13; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 36.60; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [34.14-35.73] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [36.60-36.92] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1026523.14 (4-candle hold); POI: H4 BULLISH_FVG [1018412.14-1020750.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1024978.95; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 257788.62 (5-candle hold); POI: H4 BULLISH_IFVG [251475.88-252828.96] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 253762.87; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9865.83-9885.24] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9943.01; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 2706.18; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 2735.38; POI: H1 BULLISH_IFVG [2709.00-2721.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2746.54-2772.66] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2716.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2449.92-2459.47] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [2526.61-2548.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2504.32; MACRO_INVALIDATED: BEARISH entry zone [2534.05-2540.77] reaches/exceeds H4 invalidation 2456.92
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 85192.79; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 85074.61; POI: H1 BULLISH_OB [84897.89-85053.72] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [85105.59-85253.44] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85237.26; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [119160.02-119405.55] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 119371.05
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 59831.54; awaiting 2-candle hold; Liquidity: PDH swept at 60064.16 (2-candle hold); POI: H4 BULLISH_BREAKER [58408.15-59377.17] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [60594.12-61199.74] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 59377.17; Pure PA: Support-to-Resistance polarity flip @ 59927.57; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 42659.65 (3-candle hold); POI: H1 BULLISH_FVG [42759.85-42876.38] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43082.91; Pure PA: Support-to-Resistance polarity flip @ 43149.43; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 345.47; awaiting 2-candle hold; POI: H4 BULLISH_FVG [340.33-341.90] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [344.00-345.48] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 337.81; Candlestick Trigger: BEARISH_PIN_BAR
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16201.21-16298.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16298.18-16315.54] (NO_IDM_NEEDED)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 5488.28; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 5478.49; POI: H4 BULLISH_FVG [5463.68-5473.37] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5472.79-5501.73] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5467.51; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

