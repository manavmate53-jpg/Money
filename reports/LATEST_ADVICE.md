# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-30 23:57:47 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: BSL swept at 2865.02 (3-candle hold); POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2872.84-2882.37] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2865.02; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 53.06 (3-candle hold); POI: H4 BULLISH_FVG [52.32-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [54.06-54.45] (NO_IDM_NEEDED); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 975948.61; awaiting 2-candle hold; POI: M15 BULLISH_IFVG [977395.43-977745.79] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [978872.91-979005.00] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 978832.12
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 270836.13 (4-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 272513.13; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2865.02 (3-candle hold); POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2872.84-2882.37] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2865.02; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 53.06 (3-candle hold); POI: H4 BULLISH_FVG [52.32-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [54.06-54.45] (NO_IDM_NEEDED); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 975948.61; awaiting 2-candle hold; POI: M15 BULLISH_IFVG [977395.43-977745.79] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [978872.91-979005.00] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 978832.12
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 270836.13 (4-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 272513.13; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9805.38 (3-candle hold); POI: H1 BULLISH_IFVG [9795.62-9798.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [9816.83-9848.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9808.76; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2630.55; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2650.50-2681.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [2664.85-2669.35] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2668.84; Pure PA: Support-to-Resistance polarity flip @ 2662.18; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2469.92 (3-candle hold); M15 MSS: Bullish body close shift above 2511.47; POI: H4 BULLISH_OB [2380.30-2455.84] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2523.86-2579.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2514.02; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: BSL swept at 85515.49 (4-candle hold); M15 MSS: Bearish body close shift below 85485.60; Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H1 BEARISH_FVG [85514.92-85724.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85400.83; Pure PA: Support-to-Resistance polarity flip @ 85446.35; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 119918.59 resting in front of Bearish POI
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 66653.37; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [62828.06-64056.81] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.16R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [41856.20-43192.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42769.17; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [307.91-309.18] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 305.94; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.27R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H1 BULLISH_BREAKER [16017.43-16064.28] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16153.48-16158.86] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16027.90; Pure PA: Support-to-Resistance polarity flip @ 16043.57
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 16.32 pt SL risks $3.26 (3.3%), exceeding $2.00 hard cap.

