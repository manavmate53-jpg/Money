# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 15:52:37 UTC***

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
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HL Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.01 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.89`** | **0.89%** of $100 equity |
| **Required Margin** | `$0.04` | Leverage 1:1000 |
| **Entry Zone** | **`3736.19 - 3744.47`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3685.33`** | 59.14 points distance |
| **Take Profit 1 (TP1)** | **`3892.32`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3916.55`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3803.61 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.8 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HL swept at 3715.39 (3-candle hold)
- M15 MSS: Bullish body close shift above 3748.15
- POI: H1 BULLISH_OB [3687.89-3796.54] (IDM_SWEPT_CONFIRMED)
- POI: H4 BEARISH_OB [3889.73-3997.39] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 3802.25
- k-NN Analogs (k=20): 45.0% win rate, +0.46R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 35.60 (3-candle hold); POI: H1 BULLISH_IFVG [35.58-35.75] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [36.35-36.47] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 36.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 949401.79 (2-candle hold); M15 MSS: Bearish body close shift below 947836.44; POI: H4 BULLISH_FVG [943731.50-944751.26] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [948361.32-950155.25] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 945964.61; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 233137.82; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [230959.97-231809.32] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [234263.21-234820.81] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Pure PA: Support-to-Resistance polarity flip @ 231809.32; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 9721.87 (2-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9758.04; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 3167.92 (3-candle hold); POI: M15 BULLISH_FVG [3181.18-3181.33] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3228.68-3293.53] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3196.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 1920.90 (5-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1964.01-2018.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1951.47; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 88835.05 (4-candle hold); POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89075.92-89376.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89139.55; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [120317.88-120747.35] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [120634.19-120782.73] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 120491.70; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 81576.81 (4-candle hold); M15 MSS: Bearish body close shift below 81247.41; POI: H4 BULLISH_IFVG [80569.04-81176.92] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 80389.53; Pure PA: Support-to-Resistance polarity flip @ 81176.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 510.18 pt SL risks $5.10 (5.1%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [352.03-352.61] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 356.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 15712.78; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [15727.43-15732.95] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15763.75; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5682.91-5686.42] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [5709.28-5716.59] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5691.50; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

