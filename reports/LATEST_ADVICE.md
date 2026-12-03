# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-03 06:52:35 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 12/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `26` W+L trades (`15W / 11L / 7BE`)
- **Rolling Win Rate**: **57.7%**
- **Profit Factor**: **0.44** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.08**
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
- JD75: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [3569.84-3571.04] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 4104.22 resting in front of Bearish POI; MACRO_INVALIDATED: BULLISH entry zone [3556.33-3567.11] reaches/falls below H4 invalidation 3761.33
- JD100: H1_M15_UNALIGNED: Liquidity: SSL swept at 28.59 (4-candle hold); POI: H1 BEARISH_IFVG [29.06-29.08] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 28.93; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3029.61 pt SL risks $15.15 (15.1%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 227518.95 (4-candle hold); POI: H4 BULLISH_IFVG [225601.23-226264.65] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [228788.38-228943.23] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 226264.65; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine trailing protection activation threshold to allow higher R expansion on strong HTF trend days before locking profit.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [3569.84-3571.04] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 4104.22 resting in front of Bearish POI; MACRO_INVALIDATED: BULLISH entry zone [3556.33-3567.11] reaches/falls below H4 invalidation 3761.33
- **JD100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 28.59 (4-candle hold); POI: H1 BEARISH_IFVG [29.06-29.08] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 28.93; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3029.61 pt SL risks $15.15 (15.1%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 227518.95 (4-candle hold); POI: H4 BULLISH_IFVG [225601.23-226264.65] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [228788.38-228943.23] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 226264.65; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 9713.19; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [9712.27-9737.88] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [9714.71-9736.52] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9713.19; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3010.75 (3-candle hold); POI: H4 BULLISH_OB [2969.55-3026.44] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3122.56-3263.54] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3026.44; Pure PA: Support-to-Resistance polarity flip @ 3062.60; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 25.39 pt SL risks $5.08 (5.1%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 89255.29; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [88559.96-88692.00] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [89266.50-89534.62] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 89266.50; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [118399.26-118838.61] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 119862.30; Pure PA: Support-to-Resistance polarity flip @ 120065.38; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 73625.90; awaiting 2-candle hold; POI: H1 BULLISH_OB [72372.29-73129.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 73077.95; Candlestick Trigger: BEARISH_ENGULFING
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 39942.26 (4-candle hold); POI: H1 BULLISH_IFVG [39915.91-39942.26] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41044.34-42094.22] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 40554.31; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 379.30 (4-candle hold); POI: H1 BULLISH_IFVG [379.79-382.37] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [387.92-391.01] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 379.43; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16040.39 (3-candle hold); POI: H4 BULLISH_IFVG [15957.02-15989.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [5532.61-5557.91] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [5565.66-5575.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5550.53; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

