# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 04:27:38 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `12` W+L trades (`5W / 7L / 7BE`)
- **Rolling Win Rate**: **41.7%**
- **Profit Factor**: **0.37** (Target: $\ge 1.50$)
- **Max Drawdown**: **4.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.78**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 3904.68; awaiting 2-candle hold; Liquidity Watch: PDH wicked at 3916.55; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3834.36-3905.50] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [3967.72-3969.02] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3921.13; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Anti-Revenge Shield: Blocked re-entry on JD100 (2.0h < 2.0h post-SL cooldown)
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2954.00 pt SL risks $14.77 (14.8%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 225659.47 (2-candle hold); POI: H4 BULLISH_IFVG [224747.76-225299.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [227582.43-228080.97] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 228486.75; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD100.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 3904.68; awaiting 2-candle hold; Liquidity Watch: PDH wicked at 3916.55; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3834.36-3905.50] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [3967.72-3969.02] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3921.13; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Anti-Revenge Shield: Blocked re-entry on JD100 (2.0h < 2.0h post-SL cooldown)
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2954.00 pt SL risks $14.77 (14.8%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 225659.47 (2-candle hold); POI: H4 BULLISH_IFVG [224747.76-225299.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [227582.43-228080.97] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 228486.75; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9737.07 (3-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (CLEAR_DIRECT_POI); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [3228.68-3293.53] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3290.51-3363.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3231.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [1958.47-1995.78] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [2019.03-2031.92] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1971.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 89508.44 (2-candle hold); POI: H4 BULLISH_IFVG [89336.80-89415.55] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [89567.26-89621.49] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 89422.17; Pure PA: Support-to-Resistance polarity flip @ 89396.31; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 416.52 pt SL (x1.50 Jump gap buffer=624.78 pt) risks $6.25 (6.2%), exceeding $2.00 hard cap.
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 523.66 pt SL (x1.50 Jump gap buffer=785.49 pt) risks $7.85 (7.9%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 43277.12; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43203.72; Pure PA: Support-to-Resistance polarity flip @ 43001.11; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 364.32; awaiting 2-candle hold; POI: H4 BULLISH_FVG [360.78-361.51] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 364.32; Candlestick Trigger: BEARISH_PIN_BAR
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 15763.75 (2-candle hold); POI: H4 BULLISH_FVG [15660.82-15668.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 15660.82; Pure PA: Support-to-Resistance polarity flip @ 15714.40; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 5643.20 (3-candle hold); POI: H4 BULLISH_IFVG [5627.82-5644.09] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5671.94-5689.63] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

