# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 02:57:29 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `20` W+L trades (`9W / 11L / 7BE`)
- **Rolling Win Rate**: **45.0%**
- **Profit Factor**: **0.31** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.72**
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
| **Dollar Risk ($)** | **`$1.39`** | **1.39%** of $100 equity |
| **Required Margin** | `$0.16` | Leverage 1:1000 |
| **Entry Zone** | **`3130.44 - 3136.93`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3158.25`** | 27.81 points distance |
| **Take Profit 1 (TP1)** | **`3060.91`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3019.20`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3102.63 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_IFVG [3081.90-3084.71] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [3132.77-3136.43] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 3093.53
- Candlestick Trigger: BULLISH_PIN_BAR
- k-NN Analogs (k=20): 55.0% win rate, +0.81R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3788.29 (2-candle hold); POI: H4 BULLISH_IFVG [3775.07-3802.25] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [3802.25-3883.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3807.09; Pure PA: Support-to-Resistance polarity flip @ 3802.25; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 32.72 (2-candle hold); POI: H4 BEARISH_OB [34.86-36.02] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 953353.90; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [230959.97-231809.32] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [234775.63-234990.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 233137.82; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9737.07 (4-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9723.71; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2032.29 (2-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1964.01-2018.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1997.82; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.50R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 88732.58 (2-candle hold); POI: H4 BULLISH_FVG [88559.96-88692.00] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [88925.55-89229.62] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88835.05; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 119746.57 (3-candle hold); M15 MSS: Bullish body close shift above 120396.85; POI: H4 BULLISH_IFVG [121740.40-121926.72] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [122658.22-123823.79] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BULLISH SL 120546.74 sits beyond H4 invalidation 120739.14
- **JD50**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 76615.78 resting in front of Bullish POI; POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 79430.94
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42526.52; Pure PA: Support-to-Resistance polarity flip @ 42517.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [347.44-349.59] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [352.04-352.31] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 356.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15736.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 5632.29; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [5612.07-5644.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5644.88-5653.78] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

