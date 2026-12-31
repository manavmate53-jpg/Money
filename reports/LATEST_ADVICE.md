# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-31 01:43:16 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 40/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `83` W+L trades (`49W / 34L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.70** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.72**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2849.90; awaiting 3-candle hold; Liquidity: BSL swept at 2865.02 (4-candle hold); POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2872.84-2882.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2865.02; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [51.50-51.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [52.32-54.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 51.77; Pure PA: Support-to-Resistance polarity flip @ 53.06
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: PDL swept at 978974.09 (4-candle hold); Liquidity: BSL swept at 982541.70 (2-candle hold); M15 MSS: Bullish body close shift above 981252.27; POI: M15 BULLISH_BREAKER [979774.97-981252.27] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [985176.42-988933.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 981875.16; Pure PA: Support-to-Resistance polarity flip @ 980028.58; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 275057.87; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [270336.84-272630.87] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [274790.15-274791.49] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 274250.33; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2849.90; awaiting 3-candle hold; Liquidity: BSL swept at 2865.02 (4-candle hold); POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2872.84-2882.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2865.02; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [51.50-51.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [52.32-54.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 51.77; Pure PA: Support-to-Resistance polarity flip @ 53.06
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 978974.09 (4-candle hold); Liquidity: BSL swept at 982541.70 (2-candle hold); M15 MSS: Bullish body close shift above 981252.27; POI: M15 BULLISH_BREAKER [979774.97-981252.27] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [985176.42-988933.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 981875.16; Pure PA: Support-to-Resistance polarity flip @ 980028.58; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 275057.87; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [270336.84-272630.87] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [274790.15-274791.49] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 274250.33; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 17.82 pt SL risks $3.56 (3.6%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: POI: H1 BEARISH_OB [2618.07-2669.60] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2630.55
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: PDL swept at 2578.66 (2-candle hold); POI: H4 BULLISH_IFVG [2561.67-2577.58] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2608.36-2648.56] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2577.79; Pure PA: Support-to-Resistance polarity flip @ 2648.56; MACRO_INVALIDATED: BULLISH entry zone [2560.20-2567.97] reaches/falls below H4 invalidation 2585.45
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQH swept at 85611.76 (4-candle hold); Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H1 BEARISH_FVG [85514.92-85724.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85400.83; Pure PA: Support-to-Resistance polarity flip @ 85485.60; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 115351.41 (2-candle hold); M15 MSS: Bullish body close shift above 115494.12; POI: M15 BULLISH_BREAKER [115922.02-116066.68] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [118607.73-119918.59] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 66184.69 (2-candle hold); POI: H4 BULLISH_OB [62828.06-64056.81] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.51R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [42037.28-42377.86] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [42279.73-43759.91] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42622.30
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [302.65-305.94] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=-0.20R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 16024.28; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [15979.98-15990.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16028.74-16041.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16027.90; Pure PA: Support-to-Resistance polarity flip @ 16042.41
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5436.08 (4-candle hold); POI: H4 BULLISH_BREAKER [5414.82-5453.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5465.74-5497.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5434.85; Pure PA: Support-to-Resistance polarity flip @ 5446.94; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

