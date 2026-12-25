# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-25 16:43:54 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 34/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `82` W+L trades (`48W / 34L / 7BE`)
- **Rolling Win Rate**: **58.5%**
- **Profit Factor**: **0.69** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.33**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2764.21; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 2775.36; POI: M15 BULLISH_OB [2754.12-2782.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2778.94; Pure PA: Support-to-Resistance polarity flip @ 2793.13; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 36.92; POI: H4 BULLISH_FVG [36.00-36.74] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [37.02-37.13] (NO_IDM_NEEDED); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1021119.19 (3-candle hold); POI: H4 BULLISH_FVG [1018412.14-1020750.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1024978.95; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: MACRO_INVALIDATED: Liquidity: PDH swept at 252876.01 (3-candle hold); M15 MSS: Bearish body close shift below 255186.21; POI: H4 BULLISH_IFVG [251475.88-252828.96] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [253306.87-255672.26] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 252361.32; MACRO_INVALIDATED: BEARISH entry zone [253580.03-253918.28] reaches/exceeds H4 invalidation 253062.36

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD10.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2764.21; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 2775.36; POI: M15 BULLISH_OB [2754.12-2782.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2778.94; Pure PA: Support-to-Resistance polarity flip @ 2793.13; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 36.92; POI: H4 BULLISH_FVG [36.00-36.74] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [37.02-37.13] (NO_IDM_NEEDED); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1021119.19 (3-candle hold); POI: H4 BULLISH_FVG [1018412.14-1020750.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1024978.95; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: PDH swept at 252876.01 (3-candle hold); M15 MSS: Bearish body close shift below 255186.21; POI: H4 BULLISH_IFVG [251475.88-252828.96] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [253306.87-255672.26] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 252361.32; MACRO_INVALIDATED: BEARISH entry zone [253580.03-253918.28] reaches/exceeds H4 invalidation 253062.36
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9953.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2710.05; awaiting 3-candle hold; Liquidity: BSL swept at 2746.54 (4-candle hold); M15 MSS: Bearish body close shift below 2735.38; POI: H1 BULLISH_OB [2706.18-2737.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2746.54-2772.66] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2748.99; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 2499.52; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2449.92-2459.47] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [2499.94-2506.00] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2456.79; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 84897.89; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [85050.34-85066.14] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [85105.59-85253.44] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85237.26; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: POI: M15 BULLISH_OB [119110.69-119644.13] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [120549.27-121074.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 119783.31
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 59244.22 (3-candle hold); POI: H4 BULLISH_BREAKER [58408.15-59377.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [59665.51-60101.13] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 59377.17; Pure PA: Support-to-Resistance polarity flip @ 59831.54; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 42727.03 (2-candle hold); POI: M15 BULLISH_IFVG [42854.72-42890.85] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43082.91; Pure PA: Support-to-Resistance polarity flip @ 43149.43; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 349.91 (4-candle hold); POI: H4 BULLISH_FVG [340.33-343.00] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [344.00-345.48] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 337.81; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 16250.31 (2-candle hold); POI: H4 BULLISH_OB [16201.21-16298.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16298.18-16315.54] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 5488.28 (2-candle hold); POI: H4 BULLISH_FVG [5463.68-5478.49] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5521.69-5545.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5481.55; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

