# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-19 04:02:58 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [2844.01-2889.12] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.62
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 1032281.29; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [1029734.94-1032172.23] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1032955.70-1034204.25] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1029734.94; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 253018.25 (2-candle hold); POI: H4 BULLISH_IFVG [247511.95-251268.72] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 249860.70; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce mandatory wider ATR stop-loss cushioning on 1HZ75V synthetic index trades to prevent normal structural noise and rapid wick retests from prematurely triggering stop-losses.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [2844.01-2889.12] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [25.51-26.43] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 26.62
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 1032281.29; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [1029734.94-1032172.23] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1032955.70-1034204.25] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1029734.94; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 253018.25 (2-candle hold); POI: H4 BULLISH_IFVG [247511.95-251268.72] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 249860.70; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9897.65 (3-candle hold); POI: H4 BULLISH_OB [9847.79-9877.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9897.65-9899.61] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9893.82; Pure PA: Support-to-Resistance polarity flip @ 9889.63; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for 1HZ75V by active_filters.json
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2104.06-2192.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2192.08-2214.28] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2163.49; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=6.95, H4 conf=0.72); k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.46R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [84948.95-84983.99] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 85054.03; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.10R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 120750.69 (5-candle hold); POI: H4 BULLISH_IFVG [120513.62-121101.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [121733.22-122952.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 121733.22; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [57743.99-57974.79] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [58441.20-58530.61] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 58262.34; Pure PA: Support-to-Resistance polarity flip @ 58836.99
- **R_75**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 39089.03; POI: H1 BULLISH_OB [38226.66-39089.03] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [39562.78-39605.60] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 425.95 (3-candle hold); POI: H4 BULLISH_IFVG [422.60-424.76] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [426.92-431.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 421.38; Pure PA: Support-to-Resistance polarity flip @ 423.58; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 32.70 pt SL risks $6.54 (6.5%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5609.27 (5-candle hold); POI: H4 BULLISH_IFVG [5504.11-5571.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5586.15-5588.29] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5557.28; Pure PA: Support-to-Resistance polarity flip @ 5565.28; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.14R <= +0.15R)

