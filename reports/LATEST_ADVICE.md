# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-22 04:13:05 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 31/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `77` W+L trades (`46W / 31L / 7BE`)
- **Rolling Win Rate**: **59.7%**
- **Profit Factor**: **0.61** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.00**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.32`** | **1.32%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`2947.10 - 2955.90`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2973.51`** | 26.41 points distance |
| **Take Profit 1 (TP1)** | **`2867.87`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`2828.25`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2920.69 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.0 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_OB [2899.88-2918.46] (IDM_SWEPT_CONFIRMED)
- POI: H4 BEARISH_IFVG [2988.98-2997.44] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 2908.41
- Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- k-NN Analogs (k=20): 65.0% win rate, +0.27R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Maintain strict adherence to the profit-lock stop-loss ratcheting mechanism on synthetic indices when initial expansion velocity stalls below 1.0R.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2818.70 (4-candle hold); POI: H4 BULLISH_FVG [2843.03-2857.46] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2875.89-2987.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2911.22; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [27.18-28.44] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 26.52; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 1011077.26 (3-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1015632.71; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [245209.95-246817.17] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 245951.68; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9847.79-9877.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9884.97-9891.15] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9897.55; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [2038.43-2100.75] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [2098.83-2159.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2083.96; Pure PA: Support-to-Resistance polarity flip @ 2112.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 85836.48; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [85569.19-85844.60] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [85844.60-86052.50] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85634.45; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.03R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 123447.54 (2-candle hold); POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [123599.31-123958.40] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123733.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56958.03-57284.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56567.57; Pure PA: Support-to-Resistance polarity flip @ 56749.17
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 42360.36 (2-candle hold); POI: H4 BULLISH_IFVG [42488.98-42616.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [43095.98-43400.08] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 43046.61; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=15.0% < 55% or avg_r=-0.47R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [399.51-408.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 384.56; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.80R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16201.21-16298.18] (CLEAR_DIRECT_POI); k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (1 H1 bars): Single-candle range spike 3.23x > 3.0x ATR_14

