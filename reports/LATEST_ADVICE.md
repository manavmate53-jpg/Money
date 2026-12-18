# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-18 05:33:38 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 27/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `70` W+L trades (`41W / 29L / 7BE`)
- **Rolling Win Rate**: **58.6%**
- **Profit Factor**: **0.59** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.22**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.03 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.47`** | **1.47%** of $100 equity |
| **Required Margin** | `$0.09` | Leverage 1:1000 |
| **Entry Zone** | **`2916.06 - 2926.91`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2948.63`** | 32.57 points distance |
| **Take Profit 1 (TP1)** | **`2834.63`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2815.31`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2883.49 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 2891.74 (3-candle hold)
- POI: H1 BULLISH_OB [2799.72-2856.02] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_IFVG [2941.07-3061.80] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 2862.50
- Pure PA: Support-to-Resistance polarity flip @ 2889.50
- Candlestick Trigger: BEARISH_PIN_BAR
- k-NN Analogs (k=20): 60.0% win rate, +1.01R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Mandate a verified sweep of internal inducement lows and a minimum of 3 confirmation candles closing in the direction of the HTF bias before triggering entries on synthetic indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 25.83; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [25.34-25.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.83; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1028189.34 (5-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1021995.99; Pure PA: Support-to-Resistance polarity flip @ 1020119.05; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 247513.31 (3-candle hold); POI: M15 BULLISH_IFVG [246206.34-246526.70] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [251268.72-257167.42] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9843.60-9851.00] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9843.60; Pure PA: Support-to-Resistance polarity flip @ 9858.17
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3076.24 (5-candle hold); POI: H1 BULLISH_OB [2994.89-3026.70] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [3040.57-3056.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3020.09; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2321.16 (4-candle hold); POI: H4 BULLISH_IFVG [2248.14-2261.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 86003.55; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 87683.27 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 86175.71; Candlestick Trigger: BULLISH_PIN_BAR
- **JD25**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 122492.99; POI: H1 BULLISH_FVG [122492.99-123636.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 123155.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 58836.99; POI: H1 BEARISH_OB [59503.80-60097.10] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 59244.80; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: MACRO_INVALIDATED: Liquidity: PDL swept at 42047.33 (2-candle hold); POI: H4 BEARISH_IFVG [43048.93-43216.43] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42306.17; MACRO_INVALIDATED: BULLISH entry zone [42063.25-42147.33] reaches/falls below H4 invalidation 43147.74
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 410.03 (2-candle hold); POI: H4 BEARISH_IFVG [426.92-431.67] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 419.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQH swept at 16183.09 (3-candle hold); Inducement Warning: Unswept IDM at 16068.637 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [16156.18-16206.32] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16168.05; Pure PA: Support-to-Resistance polarity flip @ 16172.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [5504.11-5571.67] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5549.96-5558.56] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5536.98; Pure PA: Support-to-Resistance polarity flip @ 5558.56

