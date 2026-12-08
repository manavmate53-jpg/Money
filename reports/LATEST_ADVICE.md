# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 18:42:54 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `51` W+L trades (`30W / 21L / 7BE`)
- **Rolling Win Rate**: **58.8%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.94**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3260.24; awaiting 3-candle hold; Liquidity Watch: EQH wicked at 3286.91; awaiting 3-candle hold; POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3297.70-3326.82] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3285.07
- JD100: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 24.91; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [24.41-24.95] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.91; Pure PA: Support-to-Resistance polarity flip @ 25.00; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 999836.54 (2-candle hold); Liquidity: PDH swept at 1002718.51 (4-candle hold); POI: M15 BULLISH_IFVG [1000974.58-1001634.26] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [1002856.61-1003765.82] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 249032.07 (2-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [247696.24-248546.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247837.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce strict multi-timeframe alignment checks prohibiting any long entries when H4 and Daily macro trends are distinctly bearish, regardless of local M15 inducement sweeps.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3260.24; awaiting 3-candle hold; Liquidity Watch: EQH wicked at 3286.91; awaiting 3-candle hold; POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3297.70-3326.82] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3285.07
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 24.91; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [24.41-24.95] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.91; Pure PA: Support-to-Resistance polarity flip @ 25.00; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 999836.54 (2-candle hold); Liquidity: PDH swept at 1002718.51 (4-candle hold); POI: M15 BULLISH_IFVG [1000974.58-1001634.26] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [1002856.61-1003765.82] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 249032.07 (2-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [247696.24-248546.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247837.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9759.03 (4-candle hold); POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9763.78-9765.18] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 9759.62; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2727.16-2749.88] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2779.92-2859.10] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2756.85; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.20R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2309.09; awaiting 2-candle hold; Liquidity: EQH swept at 2326.84 (4-candle hold); POI: H4 BULLISH_IFVG [2247.58-2304.45] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2355.52-2383.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2317.83; Pure PA: Support-to-Resistance polarity flip @ 2327.98; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDL swept at 88340.92 (4-candle hold); POI: M15 BULLISH_IFVG [88432.18-88460.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [88764.96-88891.97] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88697.27; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [121885.02-122086.67] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [122853.98-123245.35] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.02R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 69888.34; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [67991.97-69879.56] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 69181.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 41245.71; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [40478.71-40587.87] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [41754.24-42126.69] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41245.71; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 488.21 (4-candle hold); M15 MSS: Bearish body close shift below 481.60; POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [488.74-492.05] (CLEAR_DIRECT_POI); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 55.72 pt SL risks $11.14 (11.1%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5542.90-5545.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5572.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

