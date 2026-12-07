# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 06:53:07 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `42` W+L trades (`24W / 18L / 7BE`)
- **Rolling Win Rate**: **57.1%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.69**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3348.54 (5-candle hold); POI: H4 BULLISH_IFVG [3295.98-3330.80] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [3321.81-3331.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3282.63; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [26.41-26.67] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [28.26-29.18] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 27.21; Pure PA: Support-to-Resistance polarity flip @ 28.26; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 987192.90; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [982616.13-983983.21] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.32R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 242392.19; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 242054.02; POI: H4 BULLISH_FVG [239463.25-239664.39] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [242284.30-243085.25] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 239921.23; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Increase stop loss buffer by 0.5x ATR on all synthetic index limit entries to absorb sudden tick spikes.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3348.54 (5-candle hold); POI: H4 BULLISH_IFVG [3295.98-3330.80] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [3321.81-3331.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3282.63; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [26.41-26.67] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [28.26-29.18] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 27.21; Pure PA: Support-to-Resistance polarity flip @ 28.26; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 987192.90; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [982616.13-983983.21] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.32R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 242392.19; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 242054.02; POI: H4 BULLISH_FVG [239463.25-239664.39] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [242284.30-243085.25] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 239921.23; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9742.42 (2-candle hold); POI: H4 BULLISH_FVG [9732.77-9747.28] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9751.15-9752.04] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9732.77; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2692.86 (3-candle hold); POI: M15 BULLISH_IFVG [2702.68-2712.30] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2779.92-2859.10] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2737.10; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 22.59 pt SL risks $4.52 (4.5%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 88607.97; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [88863.50-88924.45] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88603.87; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.60R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 117751.88 (2-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117074.46; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 68563.56 (3-candle hold); Liquidity: P4HH swept at 69101.67 (2-candle hold); POI: M15 BULLISH_IFVG [68740.46-68867.29] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 69200.43; Pure PA: Support-to-Resistance polarity flip @ 69107.69; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 41838.26; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 41754.24; Pure PA: Support-to-Resistance polarity flip @ 42501.06; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 6.73 pt SL risks $3.37 (3.4%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16489.68 (2-candle hold); POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16414.89-16512.70] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16421.25; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 5529.57 (2-candle hold); M15 MSS: Bullish body close shift above 5532.19; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5545.91; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

