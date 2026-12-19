# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-19 04:37:24 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2855.35 (3-candle hold); POI: H1 BULLISH_IFVG [2805.33-2845.30] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2853.42; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [27.05-27.06] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 26.44
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 1031104.01; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 1030738.03; POI: H4 BULLISH_FVG [1029734.94-1030277.90] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1032955.70-1034204.25] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1029734.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 253018.25 (2-candle hold); POI: H4 BULLISH_IFVG [247511.95-251268.72] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 249860.70; Pure PA: Support-to-Resistance polarity flip @ 250588.76; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce mandatory wider ATR stop-loss cushioning on 1HZ75V synthetic index trades to prevent normal structural noise and rapid wick retests from prematurely triggering stop-losses.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2855.35 (3-candle hold); POI: H1 BULLISH_IFVG [2805.33-2845.30] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2853.42; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [27.05-27.06] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 26.44
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 1031104.01; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 1030738.03; POI: H4 BULLISH_FVG [1029734.94-1030277.90] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1032955.70-1034204.25] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1029734.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 253018.25 (2-candle hold); POI: H4 BULLISH_IFVG [247511.95-251268.72] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 249860.70; Pure PA: Support-to-Resistance polarity flip @ 250588.76; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9890.55 (2-candle hold); POI: H4 BULLISH_OB [9847.79-9877.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9897.65-9899.61] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 9879.03; Pure PA: Support-to-Resistance polarity flip @ 9889.63; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for 1HZ75V by active_filters.json
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2148.32 (2-candle hold); POI: H4 BULLISH_OB [2104.06-2192.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2192.08-2214.28] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2163.49; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [84972.07-84983.99] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 85054.03; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.10R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 121733.22 (2-candle hold); POI: H4 BULLISH_IFVG [121724.31-121982.46] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [121733.22-122952.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 121839.22; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=71.83, H4 conf=0.72); k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 58200.68 (3-candle hold); Liquidity Watch: BSL wicked at 58262.34; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [57743.99-57974.79] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [58430.45-58599.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 58262.34; Pure PA: Support-to-Resistance polarity flip @ 58836.99; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [38794.93-38872.23] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [40383.24-40953.69] (CLEAR_DIRECT_POI)
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 430.70; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [422.60-424.76] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [426.92-431.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 425.95; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: EQL swept at 16013.84 (3-candle hold); POI: H4 BULLISH_OB [15932.33-16005.99] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [16104.75-16181.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16060.13; MACRO_INVALIDATED: BULLISH SL 15964.79 sits beyond H4 invalidation 15975.17
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [5504.11-5571.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5586.15-5588.29] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5557.28; Pure PA: Support-to-Resistance polarity flip @ 5581.34; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

