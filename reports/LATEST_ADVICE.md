# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-11 23:33:01 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 21/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `58` W+L trades (`34W / 24L / 7BE`)
- **Rolling Win Rate**: **58.6%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.75**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: H1_SSL Swept + 5-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`1.92 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.05` | Leverage 1:1000 |
| **Entry Zone** | **`25.84 - 25.94`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`25.42`** | 0.52 points distance |
| **Take Profit 1 (TP1)** | **`27.50`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`28.28`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`26.46 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **3.0 hours (3 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: H1_SSL swept at 25.20 (5-candle hold)
- POI: H1 BULLISH_IFVG [25.69-25.73] (NO_IDM_NEEDED)
- POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 25.54
- Candlestick Trigger: BEARISH_PIN_BAR
- k-NN Analogs (k=20): 55.0% win rate, +0.41R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Enforce mandatory minimum confirmation candles after internal inducement sweeps and widen trailing stop trigger thresholds to allow full execution of planned R:R targets.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_BREAKER [3094.84-3212.50] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 3042.87; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 980331.46 (2-candle hold); POI: H1 BULLISH_BREAKER [977282.63-980883.30] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [980890.39-981223.38] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 981201.67; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 242579.62 (4-candle hold); POI: H4 BULLISH_IFVG [237837.92-238059.43] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [241861.41-241889.18] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 241373.51; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [9711.58-9721.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9794.88-9797.06] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9783.88; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2497.21 (2-candle hold); POI: M15 BULLISH_IFVG [2504.84-2505.19] (NO_IDM_NEEDED); POI: M15 BEARISH_BREAKER [2502.32-2517.47] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2490.60; Pure PA: Support-to-Resistance polarity flip @ 2518.83; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2274.95-2340.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2337.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 88316.22; POI: M15 BULLISH_OB [88155.48-88250.58] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [88312.31-88332.06] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88330.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 119585.69 (4-candle hold); POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120443.84; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 66965.44 (2-candle hold); POI: H1 BULLISH_IFVG [65416.56-65577.54] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 65872.82; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 41981.93 (3-candle hold); POI: H4 BULLISH_IFVG [40953.69-41952.82] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43023.94-43058.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41926.97; Pure PA: Support-to-Resistance polarity flip @ 42486.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 486.24 (4-candle hold); POI: H1 BULLISH_OB [478.29-484.45] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [488.20-497.66] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 486.24; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 16121.88; awaiting 2-candle hold; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16121.88; Candlestick Trigger: BULLISH_PIN_BAR
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5486.81-5487.41] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5500.05-5516.30] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5511.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

