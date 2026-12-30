# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-30 09:57:33 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 39/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2792.38; awaiting 3-candle hold; Liquidity Watch: BSL wicked at 2797.44; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2769.00-2772.39] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2789.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [51.50-51.85] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 976981.42 (3-candle hold); POI: H4 BEARISH_FVG [979795.50-979804.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 980028.58; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 270299.42 (3-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 269234.61

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2792.38; awaiting 3-candle hold; Liquidity Watch: BSL wicked at 2797.44; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2769.00-2772.39] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2789.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [51.50-51.85] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 976981.42 (3-candle hold); POI: H4 BEARISH_FVG [979795.50-979804.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 980028.58; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 270299.42 (3-candle hold); POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 269234.61
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9816.83 (3-candle hold); Inducement Warning: Unswept IDM at 9983.61 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 9833.85; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 2640.70 (3-candle hold); POI: H4 BULLISH_IFVG [2650.50-2681.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2668.84-2691.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2668.84; Pure PA: Support-to-Resistance polarity flip @ 2695.19; MACRO_INVALIDATED: BULLISH entry zone [2660.55-2671.22] reaches/falls below H4 invalidation 2756.98
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 34.82 pt SL risks $6.96 (7.0%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [85767.15-85789.36] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [85932.41-86153.09] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 85651.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQL swept at 119351.33 (2-candle hold); POI: H4 BULLISH_IFVG [119383.56-119621.75] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [120927.61-122086.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 119571.44; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 64056.81; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 58318.56 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 63508.57
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 389.80 pt SL risks $3.90 (3.9%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 320.90 (2-candle hold); POI: H1 BULLISH_IFVG [322.27-323.40] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [331.88-337.42] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 324.05; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 16128.56 (2-candle hold); POI: H4 BULLISH_IFVG [16064.28-16105.63] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16128.56; Pure PA: Support-to-Resistance polarity flip @ 16148.90; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5453.91 (3-candle hold); POI: H4 BULLISH_FVG [5409.60-5436.02] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5465.74-5497.88] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5434.85; Pure PA: Support-to-Resistance polarity flip @ 5463.73; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

