# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-25 14:49:05 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2818.66; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2819.10-2830.08] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2813.73-2859.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2857.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [34.14-35.73] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [37.03-37.23] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1026523.14 (4-candle hold); POI: H4 BULLISH_FVG [1018412.14-1020750.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021397.36; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 256503.37 (4-candle hold); M15 MSS: Bearish body close shift below 255186.21; POI: H4 BULLISH_IFVG [251475.88-252828.96] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [253483.89-259732.96] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 253762.87; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD10.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2818.66; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2819.10-2830.08] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2813.73-2859.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2857.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [34.14-35.73] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [37.03-37.23] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1026523.14 (4-candle hold); POI: H4 BULLISH_FVG [1018412.14-1020750.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1027707.11-1036855.35] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1021397.36; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 256503.37 (4-candle hold); M15 MSS: Bearish body close shift below 255186.21; POI: H4 BULLISH_IFVG [251475.88-252828.96] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [253483.89-259732.96] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 253762.87; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9959.04 (4-candle hold); POI: H4 BULLISH_IFVG [9958.19-9959.04] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9974.51-9998.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9957.64; Pure PA: Support-to-Resistance polarity flip @ 9959.04; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [2706.18-2737.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2746.54-2772.66] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2746.54; Pure PA: Support-to-Resistance polarity flip @ 2777.91; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 2513.42; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2449.92-2459.47] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 84912.50 (4-candle hold); POI: H1 BULLISH_IFVG [84941.22-84955.15] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [85105.59-85253.44] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 85237.26; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [120549.27-121074.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 119842.15
- **JD50**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 61199.74 (5-candle hold); POI: H4 BULLISH_BREAKER [58408.15-59377.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [60938.47-61566.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 59377.17; Pure PA: Support-to-Resistance polarity flip @ 59831.54; MACRO_INVALIDATED: BEARISH entry zone [59720.05-59821.04] reaches/exceeds H4 invalidation 55013.22
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [42457.87-42995.97] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 43243.04; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 331.00 (5-candle hold); POI: H4 BULLISH_IFVG [345.00-345.62] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 418.06 resting in front of Bearish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 344.77; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16201.21-16298.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16298.18-16315.54] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [5438.51-5457.55] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5472.79-5501.73] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5467.51; Pure PA: Support-to-Resistance polarity flip @ 5465.96; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

