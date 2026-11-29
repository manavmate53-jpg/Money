# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-29 12:57:23 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 8/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `3` W+L trades (`0W / 3L / 7BE`)
- **Rolling Win Rate**: **0.0%**
- **Profit Factor**: **0.00** (Target: $\ge 1.50$)
- **Max Drawdown**: **3.8%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.25**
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3756.19 (4-candle hold); Liquidity Watch: EQH wicked at 3797.68; awaiting 2-candle hold; POI: H1 BULLISH_OB [3687.89-3796.54] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3786.32-3806.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3800.12; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 36.58 (3-candle hold); POI: H4 BULLISH_FVG [36.40-36.58] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.53; Pure PA: Support-to-Resistance polarity flip @ 37.52; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: SSL swept at 930634.93 (4-candle hold); POI: H4 BULLISH_OB [915133.96-922270.70] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [931366.74-934555.92] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 934022.70; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1323.51 pt SL risks $6.62 (6.6%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on CRASH1000.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3756.19 (4-candle hold); Liquidity Watch: EQH wicked at 3797.68; awaiting 2-candle hold; POI: H1 BULLISH_OB [3687.89-3796.54] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3786.32-3806.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3800.12; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 36.58 (3-candle hold); POI: H4 BULLISH_FVG [36.40-36.58] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.53; Pure PA: Support-to-Resistance polarity flip @ 37.52; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 930634.93 (4-candle hold); POI: H4 BULLISH_OB [915133.96-922270.70] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [931366.74-934555.92] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 934022.70; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1323.51 pt SL risks $6.62 (6.6%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 9737.07; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [9727.05-9733.93] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 3406.83 (2-candle hold); POI: H4 BULLISH_FVG [3317.45-3377.70] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3452.67-3496.75] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3395.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 1929.18 (2-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1935.52; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 89233.83; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [89302.98-89415.55] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89396.31; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 121175.21; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [120064.99-120844.58] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [120760.71-121846.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 121016.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 612.45 pt SL (x1.50 Jump gap buffer=918.67 pt) risks $9.19 (9.2%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42719.43-43342.95] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 43001.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 371.60 (4-candle hold); POI: H4 BULLISH_IFVG [364.37-381.76] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [378.64-379.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 371.60; Pure PA: Support-to-Resistance polarity flip @ 373.19; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 15595.33 (4-candle hold); POI: M15 BULLISH_OB [15586.13-15600.14] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15657.46-15810.37] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15648.50; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Anti-Revenge Shield: Blocked re-entry on CRASH1000 (0.2h < 2.0h post-SL cooldown)

