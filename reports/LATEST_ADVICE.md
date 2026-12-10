# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-10 10:13:13 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 19/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `54` W+L trades (`31W / 23L / 7BE`)
- **Rolling Win Rate**: **57.4%**
- **Profit Factor**: **0.52** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.66**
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
| **Dollar Risk ($)** | **`$1.25`** | **1.25%** of $100 equity |
| **Required Margin** | `$0.13` | Leverage 1:1000 |
| **Entry Zone** | **`2575.27 - 2581.11`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2600.30`** | 25.03 points distance |
| **Take Profit 1 (TP1)** | **`2512.69`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2475.15`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2550.24 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_OB [2623.41-2692.43] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 55.0% win rate, +0.79R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory M15 candle close confirmation and a minimum of 3 sweep candles prior to entering limit pullbacks on Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 3268.25 (3-candle hold); POI: H4 BULLISH_IFVG [3254.61-3286.73] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3286.73-3357.81] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3246.41; Pure PA: Support-to-Resistance polarity flip @ 3310.89; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.40; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 995878.83; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [995026.85-999428.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1000893.00-1006450.19] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 1000160.42; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 239008.62 (2-candle hold); POI: M15 BEARISH_OB [240551.68-241275.19] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 240318.95; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [9760.55-9790.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [9800.47-9816.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9794.88
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2540.54 (3-candle hold); POI: H4 BULLISH_OB [2328.00-2442.16] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2507.17-2512.58] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: BSL swept at 88631.13 (3-candle hold); POI: H1 BULLISH_IFVG [88527.59-88675.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88547.14; Pure PA: Support-to-Resistance polarity flip @ 88542.00; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.64R <= +0.15R)
- **JD25**: MACRO_INVALIDATED: Liquidity: P4HL swept at 119777.75 (4-candle hold); M15 MSS: Bullish body close shift above 120359.26; POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (NO_IDM_NEEDED); MACRO_INVALIDATED: BULLISH entry zone [119767.24-119886.15] reaches/falls below H4 invalidation 119777.75
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [66621.98-67380.12] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 67868.73; Pure PA: Support-to-Resistance polarity flip @ 67641.78; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [42403.81-42429.30] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42937.13-43893.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42193.92; Pure PA: Support-to-Resistance polarity flip @ 42519.40; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [478.29-484.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [495.15-507.96] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 491.78; Pure PA: Support-to-Resistance polarity flip @ 499.56; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 16304.45; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16233.39-16252.48] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16281.72; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 5519.50 (3-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [5520.72-5572.51] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5526.58; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

