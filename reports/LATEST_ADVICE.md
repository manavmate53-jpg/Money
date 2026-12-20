# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-20 05:32:29 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 29/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `74` W+L trades (`44W / 30L / 7BE`)
- **Rolling Win Rate**: **59.5%**
- **Profit Factor**: **0.60** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.95**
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
- JD75: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [2855.04-2906.81] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2930.81
- JD100: H1_M15_UNALIGNED: POI: H1 BULLISH_BREAKER [26.86-27.24] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.37; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2790.10 pt SL risks $13.95 (14.0%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 253456.49; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 253822.51; POI: H1 BULLISH_OB [250881.19-252991.82] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Require M15 structural displacement confirmation prior to ratcheting break-even stop past 0.5R, allowing trades to breathe through initial volatility noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [2855.04-2906.81] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2930.81
- **JD100**: H1_M15_UNALIGNED: POI: H1 BULLISH_BREAKER [26.86-27.24] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.37; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2790.10 pt SL risks $13.95 (14.0%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 253456.49; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 253822.51; POI: H1 BULLISH_OB [250881.19-252991.82] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9950.27 (3-candle hold); Inducement Warning: Unswept IDM at 9834.47 resting in front of Bullish POI; POI: M15 BEARISH_OB [9946.81-9960.76] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9939.17; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2987.34 (4-candle hold); POI: H1 BULLISH_FVG [2968.08-2975.20] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [3057.36-3117.35] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2989.52; Pure PA: Support-to-Resistance polarity flip @ 3002.54; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_BREAKER [2104.06-2192.08] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2090.02; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 85275.53; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [85162.17-85261.49] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85206.31; Pure PA: Support-to-Resistance polarity flip @ 85352.37; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 123014.95 (4-candle hold); M15 MSS: Bullish body close shift above 123248.17; POI: H4 BULLISH_IFVG [121998.02-123551.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [123159.80-123559.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 123363.17; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 55572.24 (4-candle hold); Liquidity: P4HH swept at 55754.38 (2-candle hold); POI: H1 BULLISH_IFVG [55122.68-55404.36] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 55572.24; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [39790.82-40699.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [41135.95-41817.70] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40601.66; Pure PA: Support-to-Resistance polarity flip @ 41202.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [439.84-440.24] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [448.15-448.84] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 439.90
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16063.25 (2-candle hold); POI: H4 BULLISH_FVG [16032.05-16035.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [16104.75-16181.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 15990.23; Pure PA: Support-to-Resistance polarity flip @ 16060.13; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5588.04 (4-candle hold); POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5615.70-5628.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5586.15; Pure PA: Support-to-Resistance polarity flip @ 5615.23; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

