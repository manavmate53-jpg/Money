# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-19 06:22:41 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2855.35 (4-candle hold); Liquidity Watch: P4HH wicked at 2899.79; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2844.01-2889.12] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2885.68; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 26.17 (4-candle hold); Liquidity Watch: BSL wicked at 26.43; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [26.86-27.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.44; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.17R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1027848.55 (3-candle hold); POI: H1 BULLISH_BREAKER [1028642.60-1031077.12] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1032955.70-1034204.25] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1029734.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [247511.95-251268.72] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 249860.70; Pure PA: Support-to-Resistance polarity flip @ 250588.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce mandatory wider ATR stop-loss cushioning on 1HZ75V synthetic index trades to prevent normal structural noise and rapid wick retests from prematurely triggering stop-losses.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2855.35 (4-candle hold); Liquidity Watch: P4HH wicked at 2899.79; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2844.01-2889.12] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2885.68; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 26.17 (4-candle hold); Liquidity Watch: BSL wicked at 26.43; awaiting 3-candle hold; POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [26.86-27.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.44; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.17R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1027848.55 (3-candle hold); POI: H1 BULLISH_BREAKER [1028642.60-1031077.12] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1032955.70-1034204.25] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1029734.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [247511.95-251268.72] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 249860.70; Pure PA: Support-to-Resistance polarity flip @ 250588.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9891.15 (3-candle hold); POI: H4 BULLISH_OB [9847.79-9877.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9897.65-9899.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9893.82; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: POI: H1 BULLISH_FVG [3048.80-3079.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3080.99-3081.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3048.66; Pure PA: Support-to-Resistance polarity flip @ 3057.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2104.06-2192.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2192.08-2214.28] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2163.49; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=4.68, H4 conf=0.72); k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.68R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 85034.12 (4-candle hold); POI: H1 BULLISH_IFVG [84972.07-85041.63] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85054.03; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [121724.31-121982.46] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [121733.22-122952.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 121575.99; Pure PA: Support-to-Resistance polarity flip @ 122347.26; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 58262.34; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [57743.99-57974.79] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 63259.71 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 58262.34; Pure PA: Support-to-Resistance polarity flip @ 58836.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 38593.15 (4-candle hold); M15 MSS: Bullish body close shift above 39089.03; POI: H1 BULLISH_OB [38226.66-39089.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [40383.24-40953.69] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 39769.24; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [422.60-424.76] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [434.53-435.02] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 431.24
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [15932.33-16005.99] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16005.99-16062.89] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5555.83-5575.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5593.86-5597.12] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5586.15; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

