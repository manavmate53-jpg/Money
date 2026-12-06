# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 08:57:48 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `38` W+L trades (`22W / 16L / 7BE`)
- **Rolling Win Rate**: **57.9%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.88**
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
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.18`** | **1.18%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`3101.22 - 3114.32`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3140.50`** | 39.28 points distance |
| **Take Profit 1 (TP1)** | **`3003.02`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2944.10`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3061.94 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.8 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H1 BULLISH_FVG [3066.65-3077.84] (CLEAR_DIRECT_POI)
- POI: M15 BEARISH_OB [3088.99-3126.55] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 3083.27
- Pure PA: Support-to-Resistance polarity flip @ 3075.87
- Candlestick Trigger: BEARISH_PIN_BAR
- k-NN Analogs (k=20): 55.0% win rate, +0.70R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require an explicit M15 candle close below the inducement level prior to filling limit pullback orders on synthetic jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: POI: H4 BEARISH_OB [28.26-29.18] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [971621.87-973349.43] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [968522.00-976499.52] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 971621.87
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [238476.16-239510.10] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 9727.63; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [9691.94-9716.89] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 9778.31 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 9725.68; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2821.96 (3-candle hold); POI: M15 BULLISH_IFVG [2829.28-2836.29] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2916.87-2984.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2850.92; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2161.85; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2123.33-2146.14] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2198.81; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 88614.47 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [89602.66-89750.15] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89674.09; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.53R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 117452.12 (2-candle hold); POI: H4 BULLISH_IFVG [116277.15-116436.74] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [117741.72-118597.74] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117344.29; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 69107.69 (2-candle hold); POI: M15 BULLISH_IFVG [68981.31-69245.26] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [69296.83-70123.99] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 69107.69; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 43003.67; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42937.13-43893.80] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 42460.77; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 498.96 (4-candle hold); POI: H4 BULLISH_FVG [488.74-492.05] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 488.74; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16278.04 (4-candle hold); POI: H4 BULLISH_FVG [16127.27-16197.55] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [16274.73-16306.09] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 5523.05; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5500.05-5516.30] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5525.10; Pure PA: Support-to-Resistance polarity flip @ 5545.91; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

