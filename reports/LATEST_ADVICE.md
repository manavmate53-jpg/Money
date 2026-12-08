# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 23:27:38 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 18/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `52` W+L trades (`31W / 21L / 7BE`)
- **Rolling Win Rate**: **59.6%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.23**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: BSL Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.63 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`24.71 - 24.84`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`25.09`** | 0.38 points distance |
| **Take Profit 1 (TP1)** | **`23.57`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`23.50`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`24.33 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.0 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: BSL swept at 24.57 (3-candle hold)
- Inducement Warning: Unswept IDM at 24.11 resting in front of Bullish POI
- POI: H4 BEARISH_IFVG [24.31-24.61] (NO_IDM_NEEDED)
- Pure PA: Resistance-to-Support polarity flip @ 24.31
- Pure PA: Support-to-Resistance polarity flip @ 24.68
- k-NN Analogs (k=20): 55.0% win rate, +0.41R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the M15 pullback entry threshold and require wider confirmation candles when trading against higher timeframe macro downtrends.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3240.75 (5-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3297.70-3326.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3304.01; Pure PA: Support-to-Resistance polarity flip @ 3285.07; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1006725.18 (4-candle hold); Inducement Warning: Unswept IDM at 995201.16 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [1001451.71-1002799.96] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 247837.50 (4-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [246781.51-247674.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Pure PA: Support-to-Resistance polarity flip @ 246575.47; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9742.55 (3-candle hold); POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9753.04-9754.74] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9754.54; Pure PA: Support-to-Resistance polarity flip @ 9749.67; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.64R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2787.33; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2727.16-2741.20] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2779.92-2859.10] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2756.85; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2274.92 (2-candle hold); POI: H4 BULLISH_IFVG [2247.58-2304.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2317.83-2339.66] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2317.83; Pure PA: Support-to-Resistance polarity flip @ 2309.09; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [88403.94-88422.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [88764.96-88891.97] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88599.84; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 123249.47 (2-candle hold); POI: H4 BULLISH_IFVG [120604.88-121091.20] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [121885.02-122086.67] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 121885.02; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 69888.34 (4-candle hold); M15 MSS: Bearish body close shift below 69738.11; POI: H4 BULLISH_OB [66132.72-68032.79] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 68572.88; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 41865.87; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [41709.80-41746.62] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [41754.24-42126.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41401.46; Pure PA: Support-to-Resistance polarity flip @ 41973.11; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 493.13; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [502.18-514.55] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 489.20; Pure PA: Support-to-Resistance polarity flip @ 496.39; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [16144.32-16274.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16252.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: RISK_CAP_EXCEEDED: Risk $1.96 exceeds live advisor $1.50 (1.5%) ceiling

