# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-19 07:42:39 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: EQL swept at 2890.80 (4-candle hold); Liquidity Watch: BSL wicked at 2918.23; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2899.97-2907.91] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2910.04; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 27.21 (5-candle hold); POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [26.86-27.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.44; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1027848.55 (3-candle hold); Liquidity: BSL swept at 1032281.29 (2-candle hold); POI: H1 BULLISH_IFVG [1029923.86-1030738.03] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1032955.70-1034204.25] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1029734.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [247511.95-251268.72] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 249860.70; Pure PA: Support-to-Resistance polarity flip @ 250588.76; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict position sizing caps limiting utilized risk to a maximum of 1.0 percent of total fund per trade to mitigate jump-index volatility blow-ups.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2890.80 (4-candle hold); Liquidity Watch: BSL wicked at 2918.23; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2899.97-2907.91] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2910.04; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 27.21 (5-candle hold); POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [26.86-27.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.44; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1027848.55 (3-candle hold); Liquidity: BSL swept at 1032281.29 (2-candle hold); POI: H1 BULLISH_IFVG [1029923.86-1030738.03] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1032955.70-1034204.25] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1029734.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [247511.95-251268.72] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 249860.70; Pure PA: Support-to-Resistance polarity flip @ 250588.76; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9847.79-9877.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9893.82; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for 1HZ75V by active_filters.json
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2148.32 (4-candle hold); POI: H4 BULLISH_OB [2104.06-2192.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2192.08-2214.28] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2163.49; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 85275.53; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 85172.11; POI: H1 BULLISH_IFVG [85124.47-85161.74] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85172.11; Pure PA: Support-to-Resistance polarity flip @ 85352.37; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [121724.31-121982.46] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [122952.89-123598.33] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 122574.81; Pure PA: Support-to-Resistance polarity flip @ 122347.26; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 650.48 pt SL (x1.50 Jump gap buffer=975.72 pt) risks $9.76 (9.8%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [38226.66-39089.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [40383.24-40953.69] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 39769.24; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 430.70 (3-candle hold); POI: H4 BULLISH_IFVG [422.60-424.76] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [426.92-431.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 431.24; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15932.33-16005.99] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16005.99-16062.89] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 15975.17; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 5595.77 (3-candle hold); POI: H4 BULLISH_IFVG [5555.83-5575.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5593.86-5597.12] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5586.15; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

