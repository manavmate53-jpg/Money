# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-29 12:35:38 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2792.38; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2773.23-2782.08] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2789.63; Pure PA: Support-to-Resistance polarity flip @ 2819.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 43.98 (3-candle hold); POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [43.99-44.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 43.98; Pure PA: Support-to-Resistance polarity flip @ 43.93; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: MACRO_INVALIDATED: Liquidity: EQL swept at 997784.97 (2-candle hold); POI: H1 BULLISH_IFVG [997371.88-999115.26] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 1008632.59 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 999657.52; Candlestick Trigger: BEARISH_ENGULFING; MACRO_INVALIDATED: BULLISH SL 994919.66 sits beyond H4 invalidation 995298.08
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 267183.42 (2-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 268070.22 resting in front of Bearish POI; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2792.38; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2773.23-2782.08] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2789.63; Pure PA: Support-to-Resistance polarity flip @ 2819.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 43.98 (3-candle hold); POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [43.99-44.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 43.98; Pure PA: Support-to-Resistance polarity flip @ 43.93; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: EQL swept at 997784.97 (2-candle hold); POI: H1 BULLISH_IFVG [997371.88-999115.26] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 1008632.59 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 999657.52; Candlestick Trigger: BEARISH_ENGULFING; MACRO_INVALIDATED: BULLISH SL 994919.66 sits beyond H4 invalidation 995298.08
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 267183.42 (2-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 268070.22 resting in front of Bearish POI; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9828.19 (5-candle hold); Inducement Warning: Unswept IDM at 9983.61 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 9838.34; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2710.16 (3-candle hold); POI: H4 BULLISH_IFVG [2650.50-2681.27] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2705.14-2795.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2736.02; Pure PA: Support-to-Resistance polarity flip @ 2741.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2586.49; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2607.13-2631.26] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2573.94; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 85237.89; awaiting 3-candle hold; Liquidity Watch: EQH wicked at 85348.29; awaiting 3-candle hold; POI: H4 BULLISH_OB [84539.00-84821.06] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [85330.03-85514.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85310.34; Pure PA: Support-to-Resistance polarity flip @ 85328.41; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 118889.60 (2-candle hold); POI: H1 BULLISH_IFVG [118638.65-118994.28] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [118941.51-119089.33] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 118889.60; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 872.11 pt SL (x1.50 Jump gap buffer=1308.17 pt) risks $13.08 (13.1%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 43152.43; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [42279.73-43759.91] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 43185.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 335.42 (2-candle hold); POI: H1 BULLISH_OB [331.88-337.42] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [340.33-341.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 336.73; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 16005.27 (3-candle hold); POI: H4 BULLISH_IFVG [15997.33-16062.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16058.08-16068.88] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 10.41 pt SL risks $2.08 (2.1%), exceeding $2.00 hard cap.

