# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-26 00:08:40 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 35/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: EQL swept at 2818.66 (4-candle hold); POI: M15 BULLISH_OB [2808.67-2827.24] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2827.11; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [37.36-38.18] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [38.31-38.44] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 37.50; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 1020895.08; awaiting 2-candle hold; Liquidity: PDH swept at 1023527.73 (2-candle hold); M15 MSS: Bearish body close shift below 1023928.60; POI: H4 BULLISH_FVG [1018412.14-1020750.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [252828.96-256049.15] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [259031.03-259318.42] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 257845.60

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2818.66 (4-candle hold); POI: M15 BULLISH_OB [2808.67-2827.24] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2827.11; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [37.36-38.18] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [38.31-38.44] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 37.50; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 1020895.08; awaiting 2-candle hold; Liquidity: PDH swept at 1023527.73 (2-candle hold); M15 MSS: Bearish body close shift below 1023928.60; POI: H4 BULLISH_FVG [1018412.14-1020750.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [252828.96-256049.15] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [259031.03-259318.42] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 257845.60
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 9912.38 resting in front of Bullish POI; POI: H4 BEARISH_BREAKER [9948.88-9970.26] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9959.04; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2779.83 (3-candle hold); POI: H1 BULLISH_IFVG [2731.88-2748.05] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2746.54-2772.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2746.54; Pure PA: Support-to-Resistance polarity flip @ 2777.91; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [2570.66-2583.33] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2554.88
- **JD10**: H1_M15_UNALIGNED: Liquidity: BSL swept at 85192.79 (3-candle hold); POI: H1 BULLISH_OB [84897.89-85053.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85237.26; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 831.46 pt SL (x1.50 Jump gap buffer=1247.19 pt) risks $12.47 (12.5%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [60679.77-60744.07] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [60594.12-61199.74] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 60679.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 459.60 pt SL risks $4.60 (4.6%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Liquidity: EQH swept at 345.47 (2-candle hold); POI: H4 BULLISH_IFVG [345.00-345.62] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [342.97-347.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 340.77; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [16104.75-16181.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (NO_IDM_NEEDED)
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 18.76 pt SL risks $3.75 (3.8%), exceeding $2.00 hard cap.

