# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-20 09:03:07 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2911.64 (3-candle hold); POI: H1 BULLISH_OB [2855.04-2906.81] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2930.81; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [27.41-27.53] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.37; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: PDH swept at 1036929.66 (4-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1037652.32-1037944.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1032281.29; Pure PA: Support-to-Resistance polarity flip @ 1037944.99; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [250881.19-252991.82] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 253456.49; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Refine the profit-lock trigger threshold to allow a minimum of 0.5R excursion before engaging break-even ratcheting to prevent premature truncation of winning trades.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2911.64 (3-candle hold); POI: H1 BULLISH_OB [2855.04-2906.81] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2941.07-3061.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2930.81; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [27.41-27.53] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [27.79-28.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 27.37; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 1036929.66 (4-candle hold); POI: H4 BULLISH_BREAKER [1021737.22-1035057.51] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [1037652.32-1037944.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1032281.29; Pure PA: Support-to-Resistance polarity flip @ 1037944.99; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [250881.19-252991.82] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [251268.72-257167.42] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 253456.49; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9977.49 (4-candle hold); POI: H4 BULLISH_OB [9907.56-9939.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9960.76; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2927.92; awaiting 3-candle hold; Inducement Warning: Unswept IDM at 2766.46 resting in front of Bullish POI; POI: H4 BEARISH_OB [3057.36-3117.35] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2969.94
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [2051.32-2057.44] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2104.06-2192.08] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2077.02; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity: BSL swept at 85275.53 (4-candle hold); POI: H1 BULLISH_IFVG [85162.17-85261.49] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [85250.35-85421.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85247.97; Pure PA: Support-to-Resistance polarity flip @ 85352.37; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 122478.26 (2-candle hold); M15 MSS: Bearish body close shift below 122945.73; POI: H4 BULLISH_IFVG [121724.31-121982.46] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [122690.73-122737.59] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 122574.81; Pure PA: Support-to-Resistance polarity flip @ 122707.70; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [55754.38-56030.16] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [58200.68-59118.04] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 56661.78; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: MACRO_INVALIDATED: Liquidity: P4HH swept at 41307.94 (2-candle hold); POI: H4 BULLISH_FVG [39790.82-40699.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [41135.95-41817.70] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40601.66; MACRO_INVALIDATED: BEARISH SL 41906.89 sits beyond H4 invalidation 41850.62
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 428.09 (4-candle hold); Liquidity: EQH swept at 431.42 (2-candle hold); POI: H1 BULLISH_IFVG [415.23-418.15] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [430.57-434.12] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 431.14; Pure PA: Support-to-Resistance polarity flip @ 434.00; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 16102.21 (2-candle hold); POI: H4 BULLISH_OB [15948.11-16032.05] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16104.75-16181.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16145.18; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 5615.70 (2-candle hold); POI: H4 BULLISH_OB [5577.10-5615.70] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5615.70-5628.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5611.45; Pure PA: Support-to-Resistance polarity flip @ 5615.23; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

