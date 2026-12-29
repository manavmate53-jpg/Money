# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-29 11:04:06 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: BSL swept at 2820.57 (3-candle hold); POI: H1 BULLISH_IFVG [2787.32-2817.64] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2789.63; Pure PA: Support-to-Resistance polarity flip @ 2819.43; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=-0.08R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 43.98 (3-candle hold); POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [44.99-45.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42.78; Pure PA: Support-to-Resistance polarity flip @ 43.93; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: MACRO_INVALIDATED: Liquidity: PDL swept at 996979.37 (4-candle hold); POI: H1 BULLISH_IFVG [997371.88-999115.26] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [999415.27-1001489.99] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 999657.52; MACRO_INVALIDATED: BULLISH SL 994601.55 sits beyond H4 invalidation 997371.88
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 269733.04 (4-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (NO_IDM_NEEDED); POI: M15 BEARISH_BREAKER [268309.37-270481.24] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2820.57 (3-candle hold); POI: H1 BULLISH_IFVG [2787.32-2817.64] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2789.63; Pure PA: Support-to-Resistance polarity flip @ 2819.43; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=-0.08R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 43.98 (3-candle hold); POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [44.99-45.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42.78; Pure PA: Support-to-Resistance polarity flip @ 43.93; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: PDL swept at 996979.37 (4-candle hold); POI: H1 BULLISH_IFVG [997371.88-999115.26] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [999415.27-1001489.99] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 999657.52; MACRO_INVALIDATED: BULLISH SL 994601.55 sits beyond H4 invalidation 997371.88
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 269733.04 (4-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (NO_IDM_NEEDED); POI: M15 BEARISH_BREAKER [268309.37-270481.24] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9828.19 (4-candle hold); POI: M15 BULLISH_IFVG [9837.65-9847.69] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9896.49-9917.36] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9853.92; Pure PA: Support-to-Resistance polarity flip @ 9869.34; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2718.68 (4-candle hold); POI: H4 BULLISH_IFVG [2650.50-2681.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2778.27-2794.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2716.74; Pure PA: Support-to-Resistance polarity flip @ 2741.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2632.72 (3-candle hold); POI: H4 BULLISH_BREAKER [2487.84-2573.94] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2610.44-2627.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2633.93; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 85570.85 (4-candle hold); POI: H4 BULLISH_OB [84539.00-84821.06] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [85330.03-85514.17] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85310.34; Pure PA: Support-to-Resistance polarity flip @ 85328.41; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 356.79 pt SL (x1.50 Jump gap buffer=535.19 pt) risks $5.35 (5.4%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 61941.26 (2-candle hold); POI: H4 BULLISH_OB [59156.31-60806.02] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [61891.91-62405.47] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 61596.28; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 44126.36; POI: H4 BULLISH_OB [42279.73-43759.91] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [44191.27-44813.62] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43416.54; Pure PA: Support-to-Resistance polarity flip @ 44126.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [331.88-337.42] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [340.33-341.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 340.12; Pure PA: Support-to-Resistance polarity flip @ 341.96; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [15997.33-16062.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16077.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.83 exceeds live advisor $1.50 (1.5%) ceiling

