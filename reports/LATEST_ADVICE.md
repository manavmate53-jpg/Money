# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 03:03:28 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `37` W+L trades (`22W / 15L / 7BE`)
- **Rolling Win Rate**: **59.5%**
- **Profit Factor**: **0.61** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.95**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.03 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.26`** | **1.26%** of $100 equity |
| **Required Margin** | `$0.09` | Leverage 1:1000 |
| **Entry Zone** | **`3049.24 - 3058.61`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3077.34`** | 28.10 points distance |
| **Take Profit 1 (TP1)** | **`2978.99`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2936.84`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3021.14 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.3 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [3090.50-3107.68] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 3075.87
- k-NN Analogs (k=20): 55.0% win rate, +0.84R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce mandatory ATR-based SL buffer multiplication and require a minimum of 3 structural confirmation candles after internal sweep before executing entries on Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 27.40 (2-candle hold); POI: H1 BEARISH_IFVG [27.72-27.79] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 968380.38; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [240211.71-241998.59] (CLEAR_DIRECT_POI); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.80R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9725.21 (2-candle hold); POI: H4 BULLISH_IFVG [9687.42-9690.96] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9725.68; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2843.98 (3-candle hold); POI: H1 BULLISH_IFVG [2854.01-2858.31] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 3263.54 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2882.60; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2309.64 (5-candle hold); M15 MSS: Bearish body close shift below 2286.05; POI: H4 BULLISH_IFVG [2222.50-2244.17] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2240.64; Pure PA: Support-to-Resistance polarity flip @ 2257.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 88614.47 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [89602.66-89750.15] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89674.09; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDL swept at 115349.96 (4-candle hold); POI: H1 BULLISH_FVG [115536.29-115628.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [116529.27-116696.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 115379.03; Pure PA: Support-to-Resistance polarity flip @ 115735.38; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 705.60 pt SL (x1.50 Jump gap buffer=1058.40 pt) risks $10.58 (10.6%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 44380.21 (2-candle hold); M15 MSS: Bearish body close shift below 44329.31; POI: H4 BULLISH_FVG [42937.13-44050.54] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [44056.81-45047.19] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 5.94 pt SL risks $2.97 (3.0%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16173.43 (3-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16182.41-16197.55] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 16127.27; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5579.82 (4-candle hold); POI: H1 BULLISH_OB [5543.36-5563.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5556.82; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

