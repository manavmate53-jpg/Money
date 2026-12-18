# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-18 20:17:36 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 28/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: BSL swept at 2918.23 (4-candle hold); POI: H4 BULLISH_IFVG [2891.74-2897.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2910.04; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.51; awaiting 3-candle hold; Liquidity: PDH swept at 25.85 (4-candle hold); POI: H1 BULLISH_IFVG [24.76-25.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.50; Pure PA: Support-to-Resistance polarity flip @ 25.61; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: PDH swept at 1030425.42 (4-candle hold); POI: H1 BULLISH_IFVG [1025583.35-1028642.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1027308.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 243886.26 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248169.56; Pure PA: Support-to-Resistance polarity flip @ 250588.76; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce mandatory wider ATR stop-loss cushioning on 1HZ75V synthetic index trades to prevent normal structural noise and rapid wick retests from prematurely triggering stop-losses.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2918.23 (4-candle hold); POI: H4 BULLISH_IFVG [2891.74-2897.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2910.04; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.51; awaiting 3-candle hold; Liquidity: PDH swept at 25.85 (4-candle hold); POI: H1 BULLISH_IFVG [24.76-25.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.50; Pure PA: Support-to-Resistance polarity flip @ 25.61; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 1030425.42 (4-candle hold); POI: H1 BULLISH_IFVG [1025583.35-1028642.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1027308.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 243886.26 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 248169.56; Pure PA: Support-to-Resistance polarity flip @ 250588.76; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: P4HH swept at 9884.97 (2-candle hold); M15 MSS: Bullish body close shift above 9875.42; POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9883.65-9889.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9879.03; Pure PA: Support-to-Resistance polarity flip @ 9889.63; MACRO_INVALIDATED: BEARISH entry zone [9885.18-9888.09] reaches/exceeds H4 invalidation 9833.52
- **1HZ75V**: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for 1HZ75V by active_filters.json
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2104.06-2192.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2210.59-2223.54] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2223.54; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.46R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [85569.19-85844.60] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.17R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [121733.22-122952.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [122952.89-123598.33] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 122347.26; Candlestick Trigger: BULLISH_PIN_BAR
- **JD50**: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [57544.20-57667.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [58070.19-58836.99] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 57743.99
- **R_75**: MACRO_INVALIDATED: Liquidity: P4HL swept at 39605.60 (2-candle hold); POI: H4 BEARISH_BREAKER [40383.24-40953.69] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [39704.49-39796.84] reaches/falls below H4 invalidation 43147.74
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 425.95; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 415.23; POI: H4 BULLISH_IFVG [417.82-421.50] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [426.92-431.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 425.95; Pure PA: Support-to-Resistance polarity flip @ 423.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 16068.64 (4-candle hold); POI: H4 BULLISH_IFVG [16091.06-16111.00] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [16114.90-16174.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16104.75; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5555.83-5575.23] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5593.86-5597.12] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5586.15; MACRO_INVALIDATED: BEARISH entry zone [5594.44-5596.53] reaches/exceeds H4 invalidation 5519.61

