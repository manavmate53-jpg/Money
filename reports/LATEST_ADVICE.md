# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-20 08:03:19 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 29/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `75` W+L trades (`45W / 30L / 7BE`)
- **Rolling Win Rate**: **60.0%**
- **Profit Factor**: **0.61** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.16**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2964.76 (3-candle hold); POI: H1 BULLISH_IFVG [2805.33-2845.30] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2930.81; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [27.41-27.53] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.37; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 1036337.56; awaiting 2-candle hold; Liquidity: PDH swept at 1036929.66 (2-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1036798.72-1037944.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1036453.89; Pure PA: Support-to-Resistance polarity flip @ 1037944.99; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: MACRO_INVALIDATED: Liquidity: SSL swept at 252521.35 (2-candle hold); POI: H1 BULLISH_OB [250881.19-252991.82] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 253456.49; MACRO_INVALIDATED: BULLISH SL 250486.82 sits beyond H4 invalidation 250881.19

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Refine the profit-lock trigger threshold to allow a minimum of 0.5R excursion before engaging break-even ratcheting to prevent premature truncation of winning trades.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2964.76 (3-candle hold); POI: H1 BULLISH_IFVG [2805.33-2845.30] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2930.81; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [27.41-27.53] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.37; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 1036337.56; awaiting 2-candle hold; Liquidity: PDH swept at 1036929.66 (2-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1036798.72-1037944.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1036453.89; Pure PA: Support-to-Resistance polarity flip @ 1037944.99; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: SSL swept at 252521.35 (2-candle hold); POI: H1 BULLISH_OB [250881.19-252991.82] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 253456.49; MACRO_INVALIDATED: BULLISH SL 250486.82 sits beyond H4 invalidation 250881.19
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 11.91 pt SL risks $2.38 (2.4%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2935.43 (3-candle hold); POI: M15 BULLISH_IFVG [2943.11-2944.56] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3057.36-3117.35] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2969.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [2046.96-2077.02] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2077.02; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.20R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [85247.97-85356.45] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [85250.35-85421.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85247.97; Pure PA: Support-to-Resistance polarity flip @ 85352.37; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 122945.73; POI: H4 BULLISH_IFVG [121998.02-123551.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [123159.80-123559.53] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 122574.81; Pure PA: Support-to-Resistance polarity flip @ 123363.17; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 56661.78 (2-candle hold); POI: H4 BULLISH_FVG [55754.38-56705.82] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [58200.68-59118.04] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 57078.47; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [39790.82-40699.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [41135.95-41817.70] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40601.66; Pure PA: Support-to-Resistance polarity flip @ 41202.75; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 431.42; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 434.00; POI: H1 BULLISH_IFVG [430.57-430.80] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [440.24-447.35] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 431.14; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 16107.92 (5-candle hold); POI: H4 BULLISH_OB [15948.11-16032.05] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [16104.75-16181.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16063.25; Pure PA: Support-to-Resistance polarity flip @ 16060.13; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5615.70-5628.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5611.45; Pure PA: Support-to-Resistance polarity flip @ 5615.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

