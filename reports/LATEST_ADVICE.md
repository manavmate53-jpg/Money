# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-18 18:27:42 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 27/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `72` W+L trades (`42W / 30L / 7BE`)
- **Rolling Win Rate**: **58.3%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.23**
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
- JD75: H1_M15_UNALIGNED: Liquidity: EQL swept at 2890.80 (3-candle hold); Liquidity Watch: BSL wicked at 2901.62; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2891.74-2897.99] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2972.64 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2901.62; Pure PA: Support-to-Resistance polarity flip @ 2889.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 25.85; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [24.76-25.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.83; Pure PA: Support-to-Resistance polarity flip @ 25.60; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: BSL swept at 1028877.38 (2-candle hold); POI: H1 BULLISH_IFVG [1025583.35-1028642.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1027308.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [248455.38-249079.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248169.56; Pure PA: Support-to-Resistance polarity flip @ 250588.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce mandatory wider ATR stop-loss cushioning on 1HZ75V synthetic index trades to prevent normal structural noise and rapid wick retests from prematurely triggering stop-losses.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2890.80 (3-candle hold); Liquidity Watch: BSL wicked at 2901.62; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2891.74-2897.99] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2972.64 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2901.62; Pure PA: Support-to-Resistance polarity flip @ 2889.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 25.85; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [24.76-25.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.83; Pure PA: Support-to-Resistance polarity flip @ 25.60; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 1028877.38 (2-candle hold); POI: H1 BULLISH_IFVG [1025583.35-1028642.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1027308.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [248455.38-249079.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248169.56; Pure PA: Support-to-Resistance polarity flip @ 250588.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: PDL swept at 9846.74 (3-candle hold); POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [9854.14-9859.02] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9854.88; MACRO_INVALIDATED: BULLISH SL 9829.74 sits beyond H4 invalidation 9833.52
- **1HZ75V**: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for 1HZ75V by active_filters.json
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 26.75 pt SL risks $5.35 (5.4%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [85569.19-85844.60] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.17R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [121733.22-122952.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [122952.89-123598.33] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 122223.92; Pure PA: Support-to-Resistance polarity flip @ 122347.26; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [57831.39-57904.69] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [58070.19-58836.99] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 57913.51; Pure PA: Support-to-Resistance polarity flip @ 58603.73; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: MACRO_INVALIDATED: Liquidity: P4HL swept at 40129.63 (2-candle hold); POI: H1 BULLISH_IFVG [40292.69-40354.85] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [40383.24-40953.69] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 40511.06; MACRO_INVALIDATED: BULLISH entry zone [40291.83-40380.28] reaches/falls below H4 invalidation 43147.74
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 422.09; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 415.23; POI: H1 BULLISH_IFVG [415.23-418.15] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [419.01-427.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 421.38; Pure PA: Support-to-Resistance polarity flip @ 423.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 16104.75; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16091.06-16111.00] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [16156.18-16206.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16171.70; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 16.22 pt SL risks $3.24 (3.2%), exceeding $2.00 hard cap.

