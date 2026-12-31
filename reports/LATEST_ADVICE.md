# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-31 00:03:52 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2849.90; awaiting 3-candle hold; Liquidity: BSL swept at 2865.02 (4-candle hold); POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2872.84-2882.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2865.02; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [52.32-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [54.06-54.45] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 53.06; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: SSL swept at 975948.61 (2-candle hold); POI: M15 BULLISH_OB [974416.44-977374.66] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [978872.91-979005.00] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 978832.12; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 274250.33; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [270336.84-272630.87] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 274250.33; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2849.90; awaiting 3-candle hold; Liquidity: BSL swept at 2865.02 (4-candle hold); POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2872.84-2882.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2865.02; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [52.32-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [54.06-54.45] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 53.06; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 975948.61 (2-candle hold); POI: M15 BULLISH_OB [974416.44-977374.66] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [978872.91-979005.00] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 978832.12; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 274250.33; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [270336.84-272630.87] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 274250.33; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [9795.62-9798.65] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 9813.63 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 9808.76
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2630.55 (3-candle hold); Liquidity Watch: BSL wicked at 2668.84; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2650.50-2681.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [2703.27-2748.15] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2662.18; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2469.92 (4-candle hold); M15 MSS: Bullish body close shift above 2511.47; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2523.86-2579.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2560.69; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: BSL swept at 85515.49 (4-candle hold); Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H1 BEARISH_FVG [85514.92-85724.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85400.83; Pure PA: Support-to-Resistance polarity flip @ 85485.60; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [115286.15-116185.11] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 66653.37 (3-candle hold); POI: H4 BULLISH_OB [62828.06-64056.81] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [41856.20-43192.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42769.17; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [298.87-305.94] (NO_IDM_NEEDED); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.35R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H1 BULLISH_BREAKER [16017.43-16064.28] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16153.48-16158.86] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16027.90; Pure PA: Support-to-Resistance polarity flip @ 16043.57
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [5414.82-5453.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5465.74-5497.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5434.85; Pure PA: Support-to-Resistance polarity flip @ 5454.13

