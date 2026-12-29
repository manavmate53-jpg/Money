# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-29 00:13:32 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2754.38; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2759.65-2770.50] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2819.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 42.84; POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42.23-44.63] (NO_IDM_NEEDED); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 999657.52; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [997371.88-999115.26] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 1007896.99 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 1002159.65; Pure PA: Support-to-Resistance polarity flip @ 1003454.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [259833.25-261065.33] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [259880.73-268481.40] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 258104.71; Pure PA: Support-to-Resistance polarity flip @ 262267.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2754.38; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2759.65-2770.50] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2819.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 42.84; POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42.23-44.63] (NO_IDM_NEEDED); k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 999657.52; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [997371.88-999115.26] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 1007896.99 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 1002159.65; Pure PA: Support-to-Resistance polarity flip @ 1003454.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [259833.25-261065.33] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [259880.73-268481.40] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 258104.71; Pure PA: Support-to-Resistance polarity flip @ 262267.24; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 9850.41; awaiting 2-candle hold; POI: H1 BULLISH_OB [9828.19-9855.61] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9896.49-9917.36] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9853.92; Pure PA: Support-to-Resistance polarity flip @ 9869.34
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2650.50; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 2636.14; POI: H1 BULLISH_IFVG [2636.14-2643.41] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2650.50-2681.27] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2681.27; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2632.72 (3-candle hold); POI: H4 BULLISH_BREAKER [2487.84-2573.94] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQL swept at 84773.94 (4-candle hold); Liquidity Watch: P4HH wicked at 84887.12; awaiting 3-candle hold; POI: H4 BULLISH_OB [84539.00-84821.06] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [84821.06-85173.04] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 84821.06; Pure PA: Support-to-Resistance polarity flip @ 84877.60; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 118947.42; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [118580.49-119651.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [119651.48-120444.40] (NO_IDM_NEEDED); k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 61090.21; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [60806.02-61183.20] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [61543.49-61654.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 61457.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 44813.62; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 45411.01; POI: H4 BULLISH_OB [42279.73-43759.91] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [45411.01-46074.91] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 44646.20; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 330.43 (4-candle hold); POI: H1 BULLISH_OB [326.31-333.81] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [340.33-341.90] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 339.14; Pure PA: Support-to-Resistance polarity flip @ 341.96; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [16186.27-16250.31] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 10.56 pt SL risks $2.11 (2.1%), exceeding $2.00 hard cap.

