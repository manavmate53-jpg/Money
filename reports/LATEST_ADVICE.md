# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 06:22:45 UTC***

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
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.06 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.45`** | **1.45%** of $100 equity |
| **Required Margin** | `$0.16` | Leverage 1:1000 |
| **Entry Zone** | **`2704.66 - 2710.31`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2728.89`** | 24.23 points distance |
| **Take Profit 1 (TP1)** | **`2644.09`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2607.74`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2680.43 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.4 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: P4HL wicked at 2692.86; awaiting 2-candle hold
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_IFVG [2691.82-2702.82] (NO_IDM_NEEDED)
- POI: H4 BEARISH_OB [2779.92-2859.10] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 2737.10
- k-NN Analogs (k=20): 70.0% win rate, +1.43R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Increase stop loss buffer by 0.5x ATR on all synthetic index limit entries to absorb sudden tick spikes.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3348.54 (5-candle hold); POI: H4 BULLISH_IFVG [3295.98-3330.80] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [3321.81-3331.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3282.63; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [26.41-26.67] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [28.26-29.18] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 27.55; Pure PA: Support-to-Resistance polarity flip @ 28.26; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [982616.13-983983.21] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.32R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [239463.25-239664.39] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [242284.30-243085.25] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 239921.23
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 9742.42; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [9732.77-9747.28] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9751.15-9752.04] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9732.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2123.33-2146.14] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2155.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 88607.97 (4-candle hold); M15 MSS: Bullish body close shift above 88705.81; POI: H1 BULLISH_FVG [88591.13-88617.37] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [88863.50-88924.45] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88677.27; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 117344.29; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [115451.19-116740.32] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 118342.25 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 116823.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 68563.56; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [68740.46-68867.29] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 69107.69; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 41883.23; Pure PA: Support-to-Resistance polarity flip @ 42501.06; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: MACRO_INVALIDATED: Liquidity: P4HL swept at 501.78 (2-candle hold); POI: H1 BULLISH_OB [494.06-504.74] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [508.15-522.35] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BULLISH SL 493.33 sits beyond H4 invalidation 494.06
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 15819.719 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [16414.89-16512.70] (CLEAR_DIRECT_POI)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5520.09 (3-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5521.13; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

