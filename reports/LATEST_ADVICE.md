# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-05 10:52:31 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 14/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `34` W+L trades (`21W / 13L / 7BE`)
- **Rolling Win Rate**: **61.8%**
- **Profit Factor**: **0.66** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.04**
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [3179.29-3255.81] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3220.84-3293.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3222.07; Pure PA: Support-to-Resistance polarity flip @ 3291.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [27.77-28.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [28.64-29.17] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 29.23; Candlestick Trigger: BULLISH_PIN_BAR
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 962705.31; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.75R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQL swept at 232103.85 (4-candle hold); Liquidity: PDH swept at 233112.91 (2-candle hold); POI: H1 BULLISH_FVG [231774.55-231786.95] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 231826.95; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Require a minimum hold duration or a higher initial R:R threshold before activating aggressive breakeven ratcheting to prevent clipping winning trades at 0.25R.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [3179.29-3255.81] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3220.84-3293.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3222.07; Pure PA: Support-to-Resistance polarity flip @ 3291.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [27.77-28.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [28.64-29.17] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 29.23; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 962705.31; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.75R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 232103.85 (4-candle hold); Liquidity: PDH swept at 233112.91 (2-candle hold); POI: H1 BULLISH_FVG [231774.55-231786.95] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 231826.95; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 9687.57; awaiting 2-candle hold; POI: H1 BULLISH_OB [9651.07-9678.42] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9690.90-9690.96] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9684.45; Pure PA: Support-to-Resistance polarity flip @ 9688.77
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BEARISH_BREAKER [2969.55-3026.44] (NO_IDM_NEEDED)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2221.77 (3-candle hold); POI: H4 BULLISH_IFVG [2222.50-2244.17] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2244.17; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 90658.54 (4-candle hold); POI: H1 BULLISH_OB [90127.74-90630.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [90524.55-90793.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 90339.26; Pure PA: Support-to-Resistance polarity flip @ 90466.06; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [115707.51-116270.88] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [116529.27-116696.84] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 116670.24
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [71014.42-71236.07] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [72131.30-73717.84] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 72229.39; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.55R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 41279.63; awaiting 2-candle hold; POI: M15 BULLISH_IFVG [40976.87-40995.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 41226.92; Pure PA: Support-to-Resistance polarity flip @ 41279.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [427.30-440.67] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 436.97; Candlestick Trigger: BULLISH_ENGULFING; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.34, H4 conf=0.85); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=45.0% < 52% or avg_r=+0.57R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15989.52-16117.12] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 5529.57 (2-candle hold); M15 MSS: Bullish body close shift above 5527.35; POI: H4 BULLISH_OB [5471.65-5500.05] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5525.10; Pure PA: Support-to-Resistance polarity flip @ 5529.59; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

