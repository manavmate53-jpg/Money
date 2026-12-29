# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-29 12:17:41 UTC***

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
- JD75: MACRO_INVALIDATED: Liquidity: BSL swept at 2789.63 (4-candle hold); POI: H4 BULLISH_FVG [2773.23-2782.64] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2789.63; Pure PA: Support-to-Resistance polarity flip @ 2819.43; MACRO_INVALIDATED: BEARISH SL 2829.98 sits beyond H4 invalidation 2820.57
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 43.98 (3-candle hold); POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [43.99-44.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 43.52; Pure PA: Support-to-Resistance polarity flip @ 43.93; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2855.74 pt SL risks $14.28 (14.3%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 267183.42; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 268070.22 resting in front of Bearish POI

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: BSL swept at 2789.63 (4-candle hold); POI: H4 BULLISH_FVG [2773.23-2782.64] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2789.63; Pure PA: Support-to-Resistance polarity flip @ 2819.43; MACRO_INVALIDATED: BEARISH SL 2829.98 sits beyond H4 invalidation 2820.57
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 43.98 (3-candle hold); POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [43.99-44.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 43.52; Pure PA: Support-to-Resistance polarity flip @ 43.93; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2855.74 pt SL risks $14.28 (14.3%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 267183.42; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 268070.22 resting in front of Bearish POI
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9828.19 (5-candle hold); POI: M15 BULLISH_OB [9827.60-9834.31] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 9983.61 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 9838.34; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2710.16; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2650.50-2681.27] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2705.14-2795.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2694.59; Pure PA: Support-to-Resistance polarity flip @ 2741.94
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2586.49; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2607.13-2631.26] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2540.06; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: BSL swept at 85346.41 (3-candle hold); POI: H4 BULLISH_OB [84539.00-84821.06] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [85330.03-85514.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85302.39; Pure PA: Support-to-Resistance polarity flip @ 85328.41; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 334.95 pt SL (x1.50 Jump gap buffer=502.42 pt) risks $5.02 (5.0%), exceeding $2.00 hard cap.
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 842.37 pt SL (x1.50 Jump gap buffer=1263.56 pt) risks $12.64 (12.6%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [42279.73-43759.91] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43416.54; Pure PA: Support-to-Resistance polarity flip @ 44126.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [326.31-333.81] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [340.33-341.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 336.73; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 16005.27 (2-candle hold); POI: H4 BULLISH_IFVG [15997.33-16062.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16058.08-16068.88] (NO_IDM_NEEDED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.96 exceeds live advisor $1.50 (1.5%) ceiling

