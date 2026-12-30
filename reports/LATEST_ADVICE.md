# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-30 21:57:58 UTC***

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
- JD75: MACRO_INVALIDATED: Liquidity Watch: H1_BSL wicked at 2890.14; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2890.14-2940.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2865.02; MACRO_INVALIDATED: BULLISH entry zone [2845.05-2857.66] reaches/falls below H4 invalidation 2857.19
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [51.50-51.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [53.77-54.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 51.77
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 978832.12; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [976402.71-978297.70] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [979774.97-981252.27] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 980028.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 274250.33 (2-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [273035.47-273048.34] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 272513.13; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity Watch: H1_BSL wicked at 2890.14; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2758.27-2765.85] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2890.14-2940.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2865.02; MACRO_INVALIDATED: BULLISH entry zone [2845.05-2857.66] reaches/falls below H4 invalidation 2857.19
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [51.50-51.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [53.77-54.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 51.77
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 978832.12; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [976402.71-978297.70] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [979774.97-981252.27] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 980028.58; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 274250.33 (2-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [273035.47-273048.34] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 272513.13; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 10.73 pt SL risks $2.15 (2.1%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2650.50-2681.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [2703.27-2748.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2668.84; Pure PA: Support-to-Resistance polarity flip @ 2695.19
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2476.70; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2380.30-2455.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2511.47-2514.02] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2514.02; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.29R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQH swept at 85611.76 (3-candle hold); Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H1 BEARISH_FVG [85514.92-85724.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85400.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 119918.59 resting in front of Bearish POI; Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 58318.56 resting in front of Bullish POI
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 42556.43 (3-candle hold); POI: H4 BULLISH_IFVG [42037.28-42377.86] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 42769.17; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [307.91-309.18] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16064.28-16105.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16153.48-16158.86] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16078.63; Pure PA: Support-to-Resistance polarity flip @ 16104.45; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 5453.91; awaiting 3-candle hold; POI: H4 BULLISH_BREAKER [5414.82-5453.91] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5465.74-5497.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5458.00

