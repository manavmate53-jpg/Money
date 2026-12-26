# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-26 05:57:51 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2822.65 (3-candle hold); POI: H1 BULLISH_IFVG [2852.14-2854.61] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2813.73-2859.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2830.20; Pure PA: Support-to-Resistance polarity flip @ 2857.74; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [35.93-37.36] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 38.83; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.15R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [1011768.48-1015961.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1020895.08; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 257845.60; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 258024.23; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2822.65 (3-candle hold); POI: H1 BULLISH_IFVG [2852.14-2854.61] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2813.73-2859.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2830.20; Pure PA: Support-to-Resistance polarity flip @ 2857.74; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [35.93-37.36] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 38.83; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.15R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [1011768.48-1015961.18] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1020895.08; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 257845.60; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [252828.96-256049.15] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 258024.23; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 9912.38; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9865.83-9885.24] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9930.44; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2710.05; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2709.00-2721.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2746.54-2772.66] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2730.82
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 2552.20; POI: H4 BULLISH_IFVG [2449.92-2459.47] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2573.17-2587.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2554.88; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 84813.82; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BEARISH_BREAKER [84897.89-85053.72] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 84943.64
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [120928.87-120940.63] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [120835.43-123090.28] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 121233.41; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 60129.11; POI: H4 BULLISH_BREAKER [58408.15-59377.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [59952.83-60038.84] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 60038.84; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 41831.40 (2-candle hold); M15 MSS: Bearish body close shift below 42377.86; POI: H4 BULLISH_IFVG [41135.95-41817.70] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42225.82; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [345.00-345.62] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [356.42-360.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 348.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 47.20 pt SL risks $9.44 (9.4%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5464.25 (3-candle hold); POI: H1 BULLISH_OB [5438.51-5457.55] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5463.68-5464.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5450.82; Pure PA: Support-to-Resistance polarity flip @ 5460.66; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

