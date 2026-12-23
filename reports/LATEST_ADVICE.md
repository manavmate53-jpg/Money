# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-23 12:42:52 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 32/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `79` W+L trades (`46W / 33L / 7BE`)
- **Rolling Win Rate**: **58.2%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$87.02**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: SSL Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.27 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`28.38 - 28.53`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`28.09`** | 0.44 points distance |
| **Take Profit 1 (TP1)** | **`29.85`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`30.70`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`28.97 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.0 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: SSL swept at 28.55 (3-candle hold)
- Inducement Warning: Unswept IDM at 29.28 resting in front of Bearish POI
- Pure PA: Resistance-to-Support polarity flip @ 28.59
- Pure PA: Support-to-Resistance polarity flip @ 28.69
- k-NN Analogs (k=20): 60.0% win rate, +0.18R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2900.70 (3-candle hold); M15 MSS: Bearish body close shift below 2850.62; POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2853.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 1011766.01 (5-candle hold); POI: H4 BULLISH_IFVG [1019607.27-1019819.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1015201.98; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 248020.83 (3-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 245400.84; Pure PA: Support-to-Resistance polarity flip @ 247415.82; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9948.88-9970.26] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2823.67 (5-candle hold); POI: H4 BULLISH_IFVG [2895.33-2898.57] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2954.62 resting in front of Bearish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2908.61; Pure PA: Support-to-Resistance polarity flip @ 2904.32; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2290.18 (2-candle hold); M15 MSS: Bearish body close shift below 2302.03; POI: H4 BULLISH_IFVG [2257.50-2287.94] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 86216.01; POI: H4 BULLISH_IFVG [85844.60-86052.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [86316.99-86331.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 86152.45; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQH swept at 123741.12 (2-candle hold); POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [123639.01-123895.30] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 123284.37; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 59678.39; POI: H4 BULLISH_BREAKER [58200.68-59118.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [59571.93-59678.39] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 59106.27; Pure PA: Support-to-Resistance polarity flip @ 59521.15; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [42529.84-42753.19] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [43002.85-43494.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 43324.29
- **R_100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [356.42-360.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 352.66; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.62R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [16640.45-16774.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16640.45
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5527.46 (4-candle hold); POI: H4 BULLISH_IFVG [5504.11-5571.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5554.98-5565.28] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

