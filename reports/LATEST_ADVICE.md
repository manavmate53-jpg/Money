# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 02:32:44 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `11` W+L trades (`5W / 6L / 7BE`)
- **Rolling Win Rate**: **45.5%**
- **Profit Factor**: **0.43** (Target: $\ge 1.50$)
- **Max Drawdown**: **4.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.66**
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
- JD75: H1_M15_UNALIGNED: Liquidity: EQL swept at 3904.68 (4-candle hold); Liquidity: P4HH swept at 3938.45 (2-candle hold); POI: H4 BULLISH_IFVG [3834.36-3905.50] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3921.13; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 35.61 (4-candle hold); POI: H1 BULLISH_IFVG [35.62-35.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [36.40-36.58] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 35.19; Pure PA: Support-to-Resistance polarity flip @ 36.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 938051.49 (4-candle hold); POI: H4 BULLISH_OB [919114.79-928912.69] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [941672.02-945528.88] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 937975.04; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 227491.49 (2-candle hold); POI: H4 BULLISH_IFVG [224747.76-225299.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [227582.43-228080.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 227491.49; Pure PA: Support-to-Resistance polarity flip @ 228486.75; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.28R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Reinforce SMC_ICT weighting on JD100 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 3904.68 (4-candle hold); Liquidity: P4HH swept at 3938.45 (2-candle hold); POI: H4 BULLISH_IFVG [3834.36-3905.50] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3921.13; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 35.61 (4-candle hold); POI: H1 BULLISH_IFVG [35.62-35.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [36.40-36.58] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 35.19; Pure PA: Support-to-Resistance polarity flip @ 36.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 938051.49 (4-candle hold); POI: H4 BULLISH_OB [919114.79-928912.69] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [941672.02-945528.88] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 937975.04; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 227491.49 (2-candle hold); POI: H4 BULLISH_IFVG [224747.76-225299.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [227582.43-228080.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 227491.49; Pure PA: Support-to-Resistance polarity flip @ 228486.75; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.28R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9721.87 (2-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9758.04; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [3228.68-3293.53] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3317.45-3363.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3231.00; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [1914.66-1983.61] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [89336.80-89415.55] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [89567.26-89621.49] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 89422.17; Pure PA: Support-to-Resistance polarity flip @ 89602.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 121016.31; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [120064.99-120844.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [121116.75-121118.46] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 121097.46; Pure PA: Support-to-Resistance polarity flip @ 121118.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 516.84 pt SL (x1.50 Jump gap buffer=775.26 pt) risks $7.75 (7.8%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42719.43-43342.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43277.12; Pure PA: Support-to-Resistance polarity flip @ 43001.11; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 352.26 (5-candle hold); POI: H1 BULLISH_IFVG [356.49-357.06] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 360.54; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [15660.82-15668.19] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15736.48; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5627.82 (3-candle hold); M15 MSS: Bullish body close shift above 5607.05; POI: H1 BULLISH_IFVG [5607.57-5617.01] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5627.82-5644.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Pure PA: Support-to-Resistance polarity flip @ 5623.48; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)

