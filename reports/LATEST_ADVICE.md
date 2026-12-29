# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-29 08:13:00 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 38/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2746.54; awaiting 3-candle hold; Liquidity Watch: P4HH wicked at 2773.23; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2738.54-2749.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2750.72; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: BSL swept at 43.52 (4-candle hold); POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [43.59-44.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42.78; Pure PA: Support-to-Resistance polarity flip @ 43.93; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: MACRO_INVALIDATED: Liquidity: PDL swept at 999657.52 (3-candle hold); POI: H1 BULLISH_OB [997734.36-1003452.39] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1002635.43-1005667.82] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1000070.37; MACRO_INVALIDATED: BULLISH SL 996517.54 sits beyond H4 invalidation 997371.88
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (NO_IDM_NEEDED)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2746.54; awaiting 3-candle hold; Liquidity Watch: P4HH wicked at 2773.23; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2738.54-2749.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2750.72; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 43.52 (4-candle hold); POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [43.59-44.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42.78; Pure PA: Support-to-Resistance polarity flip @ 43.93; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: PDL swept at 999657.52 (3-candle hold); POI: H1 BULLISH_OB [997734.36-1003452.39] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1002635.43-1005667.82] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1000070.37; MACRO_INVALIDATED: BULLISH SL 996517.54 sits beyond H4 invalidation 997371.88
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (NO_IDM_NEEDED)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 9834.47; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [9828.19-9837.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [9837.65-9846.44] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9838.34; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2705.14; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2650.50-2681.27] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2705.14-2795.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2694.59; Pure PA: Support-to-Resistance polarity flip @ 2741.94
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2604.77-2612.21] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2573.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 85613.63; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [85077.34-85570.44] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [85596.08-85597.57] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85346.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 119351.33; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [118638.65-118994.28] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [119651.48-120444.40] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 60925.83 (4-candle hold); POI: H4 BULLISH_OB [59156.31-60806.02] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [61891.91-62405.47] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 60663.52; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [43870.79-43929.75] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [44191.27-44813.62] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43922.68; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: EQH swept at 343.88 (4-candle hold); POI: H1 BULLISH_OB [331.88-337.42] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [340.33-341.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 340.12; Pure PA: Support-to-Resistance polarity flip @ 341.96; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [16097.60-16127.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16125.73; Pure PA: Support-to-Resistance polarity flip @ 16148.90; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 5425.85; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 5420.02; POI: H1 BULLISH_FVG [5427.81-5429.27] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5465.74-5497.88] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

