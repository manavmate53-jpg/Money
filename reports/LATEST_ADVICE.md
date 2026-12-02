# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 02:02:51 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 11/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `23` W+L trades (`12W / 11L / 7BE`)
- **Rolling Win Rate**: **52.2%**
- **Profit Factor**: **0.35** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.13**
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
- JD75: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 3709.44 (5-candle hold); POI: H4 BULLISH_IFVG [3885.80-3889.73] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3863.89; MACRO_INVALIDATED: BULLISH entry zone [3870.10-3879.36] reaches/falls below H4 invalidation 3979.61
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 51.13 resting in front of Bearish POI
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [960951.07-963153.66] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [966809.84-967351.10] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 966576.77; Pure PA: Support-to-Resistance polarity flip @ 967180.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1634.35 pt SL risks $8.17 (8.2%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Reinforce SMC_ICT weighting on JD100 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 3709.44 (5-candle hold); POI: H4 BULLISH_IFVG [3885.80-3889.73] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3863.89; MACRO_INVALIDATED: BULLISH entry zone [3870.10-3879.36] reaches/falls below H4 invalidation 3979.61
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 51.13 resting in front of Bearish POI
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [960951.07-963153.66] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [966809.84-967351.10] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 966576.77; Pure PA: Support-to-Resistance polarity flip @ 967180.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1634.35 pt SL risks $8.17 (8.2%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9710.06 (4-candle hold); POI: H1 BULLISH_OB [9687.41-9710.99] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9732.30; Pure PA: Support-to-Resistance polarity flip @ 9737.88; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: RISK_CAP_EXCEEDED: Risk $1.63 exceeds live advisor $1.50 (1.5%) ceiling
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [1935.52-2028.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [2016.25-2021.94] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1982.32; Pure PA: Support-to-Resistance polarity flip @ 2022.52; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 89863.75 (3-candle hold); POI: H4 BULLISH_BREAKER [89331.57-89639.30] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89731.64-90039.99] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89672.56; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 467.96 pt SL (x1.50 Jump gap buffer=701.94 pt) risks $7.02 (7.0%), exceeding $2.00 hard cap.
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 556.77 pt SL (x1.50 Jump gap buffer=835.16 pt) risks $8.35 (8.4%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Hurst/ADX Chop Gate: Blocked entry in RANDOM_WALK_CHOP (H=0.548, ADX=13.2, ER=0.13)
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 376.21 (5-candle hold); POI: H4 BULLISH_IFVG [364.32-370.64] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [384.32-391.01] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: EQL swept at 15814.87 (4-candle hold); Liquidity: BSL swept at 15839.50 (2-candle hold); POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15806.06; Pure PA: Support-to-Resistance polarity flip @ 15812.62; MACRO_INVALIDATED: BEARISH SL 15865.13 sits beyond H4 invalidation 15846.71
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 14.02 pt SL risks $2.80 (2.8%), exceeding $2.00 hard cap.

