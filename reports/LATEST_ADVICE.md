# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-28 10:43:12 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 37/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2839.78; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 2827.12; POI: H1 BULLISH_OB [2751.90-2827.12] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2819.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [40.91-42.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [44.99-45.87] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 999657.52 (2-candle hold); POI: H1 BULLISH_IFVG [997371.88-999115.26] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 998192.81; Pure PA: Support-to-Resistance polarity flip @ 1003454.01; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 256971.67; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [258070.64-259833.25] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 256971.67; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2839.78; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 2827.12; POI: H1 BULLISH_OB [2751.90-2827.12] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2819.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [40.91-42.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [44.99-45.87] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 999657.52 (2-candle hold); POI: H1 BULLISH_IFVG [997371.88-999115.26] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 998192.81; Pure PA: Support-to-Resistance polarity flip @ 1003454.01; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 256971.67; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [258070.64-259833.25] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 256971.67; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9890.59 (2-candle hold); POI: H4 BULLISH_IFVG [9879.29-9888.21] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9896.49-9917.36] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9886.01; Pure PA: Support-to-Resistance polarity flip @ 9888.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2705.14-2795.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2778.27-2794.68] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2759.06
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 2390.80 (5-candle hold); POI: H1 BULLISH_IFVG [2443.09-2455.82] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2487.84-2573.94] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2455.84; Pure PA: Support-to-Resistance polarity flip @ 2487.84; MACRO_INVALIDATED: BULLISH entry zone [2464.11-2471.57] reaches/falls below H4 invalidation 2512.93
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [84869.55-85105.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [85213.04-85328.41] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85105.62; Pure PA: Support-to-Resistance polarity flip @ 85328.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDL swept at 121729.76 (4-candle hold); POI: H4 BULLISH_IFVG [121436.03-122479.33] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [123503.17-123702.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 123181.48; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 62233.12 (4-candle hold); M15 MSS: Bearish body close shift below 61776.56; POI: H4 BULLISH_OB [59156.31-60806.02] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [61865.42-62670.20] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 60663.52; Pure PA: Support-to-Resistance polarity flip @ 61183.20; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42726.14 (4-candle hold); POI: H4 BULLISH_BREAKER [41856.20-43192.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42626.72; Pure PA: Support-to-Resistance polarity flip @ 43185.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 332.91 (5-candle hold); POI: H1 BULLISH_IFVG [337.53-338.01] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [340.33-341.90] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 341.96; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 16183.95 (2-candle hold); POI: H1 BULLISH_IFVG [16127.45-16169.38] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16125.73; Pure PA: Support-to-Resistance polarity flip @ 16157.24; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 5493.68; awaiting 3-candle hold; Liquidity Watch: EQH wicked at 5505.54; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5471.26-5488.98] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5521.69-5545.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5489.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

