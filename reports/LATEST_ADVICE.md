# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-18 22:52:42 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2836.03; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 2862.96; POI: H1 BULLISH_OB [2781.51-2809.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2853.42; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 26.43; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [24.76-25.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.19; Pure PA: Support-to-Resistance polarity flip @ 25.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: BSL swept at 1028877.38 (2-candle hold); POI: H1 BULLISH_IFVG [1025583.35-1028642.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1027308.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: SSL swept at 250588.76 (2-candle hold); POI: H4 BULLISH_IFVG [247511.95-251268.72] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce mandatory wider ATR stop-loss cushioning on 1HZ75V synthetic index trades to prevent normal structural noise and rapid wick retests from prematurely triggering stop-losses.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2836.03; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 2862.96; POI: H1 BULLISH_OB [2781.51-2809.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2853.42; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 26.43; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [24.76-25.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.19; Pure PA: Support-to-Resistance polarity flip @ 25.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 1028877.38 (2-candle hold); POI: H1 BULLISH_IFVG [1025583.35-1028642.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1027308.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 250588.76 (2-candle hold); POI: H4 BULLISH_IFVG [247511.95-251268.72] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 9879.81; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9883.65-9889.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9879.03; Pure PA: Support-to-Resistance polarity flip @ 9889.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for 1HZ75V by active_filters.json
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 2185.80; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2104.06-2192.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2192.08-2214.28] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2223.54; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.53R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [85134.68-85219.00] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [85569.19-85844.60] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85352.37; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.17R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [120513.62-121101.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [121733.22-122952.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 120311.50; Pure PA: Support-to-Resistance polarity flip @ 121325.68
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 57358.26 (2-candle hold); M15 MSS: Bullish body close shift above 57522.09; POI: H1 BULLISH_IFVG [57522.09-57553.14] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [58070.19-58836.99] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 57743.99; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BEARISH_BREAKER [40383.24-40953.69] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 39769.24
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 425.95 (4-candle hold); POI: H4 BULLISH_IFVG [422.60-424.76] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [426.92-431.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 421.38; Pure PA: Support-to-Resistance polarity flip @ 423.58; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.41R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 16068.64 (3-candle hold); POI: H4 BULLISH_FVG [16005.99-16062.89] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [16114.90-16174.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16114.90; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5555.83-5575.23] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5590.94-5614.03] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5586.15; Pure PA: Support-to-Resistance polarity flip @ 5612.37; MACRO_INVALIDATED: BEARISH entry zone [5602.08-5604.07] reaches/exceeds H4 invalidation 5519.61

