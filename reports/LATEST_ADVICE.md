# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-19 10:48:08 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 28/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `73` W+L trades (`43W / 30L / 7BE`)
- **Rolling Win Rate**: **58.9%**
- **Profit Factor**: **0.59** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.67**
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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [2805.33-2845.30] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 2972.64 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2853.42; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 27.24; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [26.86-27.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.44; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: BSL swept at 1032281.29 (2-candle hold); POI: H1 BULLISH_IFVG [1029923.86-1030738.03] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1031694.35-1032598.76] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1029734.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [247511.95-251268.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict position sizing caps limiting utilized risk to a maximum of 1.0 percent of total fund per trade to mitigate jump-index volatility blow-ups.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [2805.33-2845.30] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 2972.64 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2853.42; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 27.24; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [26.86-27.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.44; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 1032281.29 (2-candle hold); POI: H1 BULLISH_IFVG [1029923.86-1030738.03] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1031694.35-1032598.76] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1029734.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [247511.95-251268.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9904.63 (2-candle hold); POI: H4 BULLISH_OB [9847.79-9877.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9893.82; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2990.31; awaiting 3-candle hold; Inducement Warning: Unswept IDM at 2533.87 resting in front of Bullish POI; POI: H4 BEARISH_OB [3057.36-3117.35] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3012.29
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2178.31; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2104.06-2192.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2192.08-2214.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2178.31; Pure PA: Support-to-Resistance polarity flip @ 2163.49; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 85034.12; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [84972.07-85041.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [85275.53-85352.37] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85054.03; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [121724.31-121982.46] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [122952.89-123598.33] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 123012.68; Pure PA: Support-to-Resistance polarity flip @ 123598.33; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 57154.31 (3-candle hold); POI: M15 BULLISH_OB [56984.18-57119.75] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [57592.08-58200.68] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 57078.47; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [38226.66-39089.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [40383.24-40953.69] (CLEAR_DIRECT_POI); k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 425.95 (3-candle hold); POI: H4 BULLISH_IFVG [417.82-421.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [426.92-431.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 421.38; Pure PA: Support-to-Resistance polarity flip @ 423.58; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 24.98 pt SL risks $5.00 (5.0%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 5603.03 (3-candle hold); M15 MSS: Bearish body close shift below 5585.61; POI: H4 BULLISH_IFVG [5555.83-5575.23] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [5601.59-5607.96] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5586.15; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

