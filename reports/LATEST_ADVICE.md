# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 02:03:07 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `11` W+L trades (`5W / 6L / 7BE`)
- **Rolling Win Rate**: **45.5%**
- **Profit Factor**: **0.43** (Target: $\ge 1.50$)
- **Max Drawdown**: **4.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.66**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: EQL Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.04`** | **1.04%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`3865.88 - 3873.98`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3839.26`** | 34.72 points distance |
| **Take Profit 1 (TP1)** | **`3960.78`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3990.61`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3908.70 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: EQL swept at 3904.68 (2-candle hold)
- POI: H4 BULLISH_IFVG [3834.36-3905.50] (NO_IDM_NEEDED)
- Inducement Warning: Unswept IDM at 3945.14 resting in front of Bearish POI
- Pure PA: Resistance-to-Support polarity flip @ 3921.13
- k-NN Analogs (k=20): 45.0% win rate, +0.62R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Reinforce SMC_ICT weighting on JD100 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 35.61 (2-candle hold); Liquidity: P4HH swept at 36.35 (4-candle hold); POI: H1 BULLISH_IFVG [35.62-35.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [36.40-36.58] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 34.92; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3320.01 pt SL risks $16.60 (16.6%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 225253.56 (5-candle hold); POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [227582.43-228080.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 227491.49; Pure PA: Support-to-Resistance polarity flip @ 228486.75; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9723.28 (3-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3251.34-3278.59] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3317.45-3363.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3231.00; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [1958.47-1995.78] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1987.25; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [89336.80-89415.55] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [89447.78-89598.87] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89422.17; Pure PA: Support-to-Resistance polarity flip @ 89602.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 121016.31 (2-candle hold); POI: H1 BULLISH_BREAKER [120064.99-120844.58] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [121116.75-121118.46] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 121016.31; Pure PA: Support-to-Resistance polarity flip @ 121118.46; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [79648.63-79822.51] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 42733.99 (3-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42719.43-43342.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43203.72; Pure PA: Support-to-Resistance polarity flip @ 43001.11; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 7.42 pt SL risks $3.71 (3.7%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 15810.37 (4-candle hold); POI: H4 BULLISH_FVG [15660.82-15668.19] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15736.48; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=15.0% < 42% or avg_r=-0.47R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 5607.05; POI: H1 BULLISH_IFVG [5607.57-5617.01] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5627.82-5644.09] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Pure PA: Support-to-Resistance polarity flip @ 5623.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

