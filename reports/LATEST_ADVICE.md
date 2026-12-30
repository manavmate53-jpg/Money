# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-30 23:08:01 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: BSL swept at 2865.02 (4-candle hold); POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2872.84-2882.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2865.02; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 53.06 (3-candle hold); M15 MSS: Bullish body close shift above 53.77; POI: H4 BULLISH_FVG [52.32-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [54.06-54.45] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.10, H4 conf=0.76); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 975948.61; awaiting 2-candle hold; POI: H1 BEARISH_IFVG [978872.91-979005.00] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 978832.12
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 270836.13; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [271620.51-272513.38] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 270299.42; Pure PA: Support-to-Resistance polarity flip @ 271448.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2865.02 (4-candle hold); POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2872.84-2882.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2865.02; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 53.06 (3-candle hold); M15 MSS: Bullish body close shift above 53.77; POI: H4 BULLISH_FVG [52.32-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [54.06-54.45] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.10, H4 conf=0.76); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.06R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 975948.61; awaiting 2-candle hold; POI: H1 BEARISH_IFVG [978872.91-979005.00] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 978832.12
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 270836.13; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [271620.51-272513.38] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 270299.42; Pure PA: Support-to-Resistance polarity flip @ 271448.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9805.38 (3-candle hold); POI: H1 BULLISH_IFVG [9795.62-9798.65] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [9816.83-9848.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9808.76; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.56R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2668.84 (3-candle hold); POI: H4 BULLISH_IFVG [2650.50-2681.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [2656.50-2669.35] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2662.18; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2510.86 (4-candle hold); M15 MSS: Bullish body close shift above 2511.47; POI: H4 BULLISH_OB [2380.30-2455.84] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2549.92-2553.39] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2560.69; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 85515.49; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 85485.60; POI: H4 BULLISH_OB [84539.00-84821.06] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [85514.92-85724.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85400.83; Pure PA: Support-to-Resistance polarity flip @ 85421.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 119918.59 resting in front of Bearish POI
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 66653.37 (3-candle hold); POI: H4 BULLISH_OB [62828.06-64056.81] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [66573.06-66582.54] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 42749.81 (2-candle hold); POI: H4 BULLISH_BREAKER [41856.20-43192.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42769.17; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [307.91-309.18] (NO_IDM_NEEDED); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.74R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [16064.28-16105.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16153.48-16158.86] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16078.63; Pure PA: Support-to-Resistance polarity flip @ 16129.01
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 10.47 pt SL risks $2.09 (2.1%), exceeding $2.00 hard cap.

