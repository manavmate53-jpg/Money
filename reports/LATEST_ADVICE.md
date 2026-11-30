# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 14:07:13 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 9/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `14` W+L trades (`6W / 8L / 7BE`)
- **Rolling Win Rate**: **42.9%**
- **Profit Factor**: **0.34** (Target: $\ge 1.50$)
- **Max Drawdown**: **5.2%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.96**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HL Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.02 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.08`** | **1.08%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`3716.14 - 3724.53`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3688.52`** | 36.01 points distance |
| **Take Profit 1 (TP1)** | **`3814.56`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3847.33`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3760.54 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.1 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HL swept at 3715.39 (4-candle hold)
- POI: H1 BULLISH_OB [3687.89-3796.54] (IDM_SWEPT_CONFIRMED)
- POI: H4 BEARISH_OB [3889.73-3997.39] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 3737.17
- Candlestick Trigger: BEARISH_PIN_BAR
- k-NN Analogs (k=20): 50.0% win rate, +0.64R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 35.35 (4-candle hold); POI: H1 BULLISH_IFVG [35.58-35.75] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [36.35-36.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 36.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [946846.43-946889.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 949401.79; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [228788.38-228943.23] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 227491.49; Pure PA: Support-to-Resistance polarity flip @ 228486.75; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 9721.87; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9720.87-9732.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9723.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: M15 BULLISH_OB [3165.62-3186.33] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3228.68-3293.53] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3196.79
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 37.44 pt SL risks $7.49 (7.5%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89075.92-89376.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88925.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 120491.70 (2-candle hold); POI: H1 BULLISH_IFVG [120317.88-120747.35] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [120634.19-120782.73] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 120587.00; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [80569.04-81176.92] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 81662.86
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 42241.66 (3-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [42248.93-42999.85] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42526.52; Pure PA: Support-to-Resistance polarity flip @ 43001.11; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 351.97 (4-candle hold); POI: H1 BULLISH_IFVG [353.62-354.37] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 356.86; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 15712.78 (2-candle hold); POI: H1 BULLISH_IFVG [15688.18-15730.85] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15697.08; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 5691.30; POI: H4 BULLISH_IFVG [5682.91-5686.42] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [5688.61-5702.68] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5676.82; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

