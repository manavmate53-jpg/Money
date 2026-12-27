# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-27 08:47:54 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 36/30)`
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2875.89-2987.86] (NO_IDM_NEEDED)
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 42.21 (4-candle hold); POI: H4 BULLISH_FVG [39.89-40.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [41.64-41.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 39.72; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [997371.88-999115.26] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 1003074.41 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 998192.81; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [260668.14-265084.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 265084.91; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2875.89-2987.86] (NO_IDM_NEEDED)
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 42.21 (4-candle hold); POI: H4 BULLISH_FVG [39.89-40.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [41.64-41.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 39.72; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [997371.88-999115.26] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 1003074.41 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 998192.81; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [260668.14-265084.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 265084.91; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [9872.20-9875.03] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9885.24-9903.44] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9888.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2778.29 (4-candle hold); POI: H4 BULLISH_IFVG [2755.41-2772.66] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2765.15; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2471.71 (4-candle hold); POI: H4 BULLISH_IFVG [2449.92-2459.47] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2526.13-2536.85] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2482.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 84539.00 (4-candle hold); POI: M15 BULLISH_IFVG [84595.58-84600.55] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [84869.55-85105.18] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 84773.02; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 123903.48; awaiting 2-candle hold; POI: H4 BULLISH_FVG [123503.17-123800.77] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 123629.29; Candlestick Trigger: BEARISH_PIN_BAR
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [61457.99-61642.55] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [61995.31-62233.12] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 61457.99; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42098.98 (2-candle hold); POI: H4 BULLISH_FVG [41259.46-41936.54] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41856.20-43192.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42037.28; Pure PA: Support-to-Resistance polarity flip @ 42225.82; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 4.05 pt SL risks $2.03 (2.0%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 16026.36 (2-candle hold); POI: H4 BULLISH_IFVG [15997.33-16062.05] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16107.85-16142.78] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16086.84; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [5438.57-5474.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5521.69-5545.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5500.13

