# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 02:32:40 UTC***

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
| **Entry Zone** | **`3049.28 - 3058.58`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3077.18`** | 27.90 points distance |
| **Take Profit 1 (TP1)** | **`2979.53`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2937.68`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3021.38 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.2 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [3090.50-3107.68] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 3075.87
- Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- k-NN Analogs (k=20): 55.0% win rate, +0.93R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce mandatory ATR-based SL buffer multiplication and require a minimum of 3 structural confirmation candles after internal sweep before executing entries on Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 27.40 (2-candle hold); POI: H1 BEARISH_IFVG [27.72-27.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.08; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 968380.38; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [240211.71-241998.59] (CLEAR_DIRECT_POI); k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=45.0% < 52% or avg_r=+0.57R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9723.30 (4-candle hold); POI: H4 BULLISH_IFVG [9687.42-9690.96] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9722.35-9722.86] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9725.68; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2849.63 (2-candle hold); POI: H1 BULLISH_IFVG [2854.01-2858.31] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 3263.54 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2882.60; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2276.53 (3-candle hold); M15 MSS: Bearish body close shift below 2286.05; POI: H4 BULLISH_IFVG [2222.50-2244.17] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2240.64; Pure PA: Support-to-Resistance polarity flip @ 2304.45; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 88614.47 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [89602.66-89750.15] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 89674.09; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDL swept at 115349.96 (2-candle hold); Liquidity: P4HH swept at 115567.10 (2-candle hold); POI: H1 BULLISH_FVG [114875.29-115057.81] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [116529.27-116696.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 115379.03; Pure PA: Support-to-Resistance polarity flip @ 115735.38; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 71019.93 (2-candle hold); POI: M15 BULLISH_OB [70587.80-70821.99] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [71521.31-71715.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 70686.46; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.64R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 44608.26 (4-candle hold); M15 MSS: Bearish body close shift below 44329.31; POI: H4 BULLISH_FVG [42937.13-44103.98] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [44056.81-45047.19] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 449.74; POI: H4 BULLISH_FVG [454.58-467.15] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.40R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16035.64-16127.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16182.41-16197.55] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 16127.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5579.82 (3-candle hold); POI: H4 BULLISH_FVG [5500.05-5516.30] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5579.82; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

