# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 21:03:32 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `41` W+L trades (`24W / 17L / 7BE`)
- **Rolling Win Rate**: **58.5%**
- **Profit Factor**: **0.58** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.78**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.63 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`25.29 - 25.42`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`25.67`** | 0.38 points distance |
| **Take Profit 1 (TP1)** | **`24.15`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`23.58`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`24.91 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H1 BEARISH_FVG [25.25-25.71] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 25.79
- Candlestick Trigger: BULLISH_PIN_BAR
- k-NN Analogs (k=20): 65.0% win rate, +0.87R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce a strict requirement for at least 3 confirmation candles following an inducement sweep before allowing limit execution on JD10.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [3138.17-3156.98] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3152.28; Pure PA: Support-to-Resistance polarity flip @ 3179.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 980890.39 (2-candle hold); POI: H4 BULLISH_FVG [975865.76-978034.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 975865.76; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 235119.66 (3-candle hold); POI: H4 BULLISH_FVG [234765.17-236270.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [235645.05-236270.50] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 236309.72; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; MACRO_INVALIDATED: BULLISH SL 234033.64 sits beyond H4 invalidation 234166.65
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9732.77 (3-candle hold); POI: H1 BULLISH_BREAKER [9712.49-9728.26] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9725.13; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2761.95-2768.84] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2776.67-2779.92] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2808.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 2104.20 (3-candle hold); POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2123.33-2146.14] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2155.55; MACRO_INVALIDATED: BULLISH SL 2093.56 sits beyond H4 invalidation 2101.52
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 212.17 pt SL (x1.50 Jump gap buffer=318.25 pt) risks $3.18 (3.2%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [115462.63-115735.38] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [117741.72-118597.74] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 115750.83; Pure PA: Support-to-Resistance polarity flip @ 115932.47
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 68124.55 (4-candle hold); POI: M15 BULLISH_IFVG [68586.45-68936.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [70123.99-71356.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 69107.69; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [43141.20-43572.46] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [42937.13-43893.80] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 43572.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [494.06-504.74] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [508.15-522.35] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 40.19 pt SL risks $8.04 (8.0%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 5543.68 (3-candle hold); M15 MSS: Bearish body close shift below 5532.41; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5523.05; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

