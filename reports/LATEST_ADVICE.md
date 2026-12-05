# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-05 08:03:04 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 14/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `34` W+L trades (`21W / 13L / 7BE`)
- **Rolling Win Rate**: **61.8%**
- **Profit Factor**: **0.66** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.04**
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
| **Recommended Lot Size** | **`2.7 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.08` | Leverage 1:1000 |
| **Entry Zone** | **`28.28 - 28.38`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`28.65`** | 0.37 points distance |
| **Take Profit 1 (TP1)** | **`27.36`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`27.18`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`27.91 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.8 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H1 BULLISH_FVG [27.96-28.09] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_FVG [28.24-28.42] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 55.0% win rate, +0.60R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Require a minimum hold duration or a higher initial R:R threshold before activating aggressive breakeven ratcheting to prevent clipping winning trades at 0.25R.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [3255.81-3265.40] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [3265.62-3283.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3222.07; Pure PA: Support-to-Resistance polarity flip @ 3291.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 966146.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 231406.73; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [230935.73-231523.28] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 232812.56 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 231292.45; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9667.57 (2-candle hold); Liquidity: BSL swept at 9679.90 (4-candle hold); POI: H1 BULLISH_OB [9651.07-9678.42] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9690.90-9690.96] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9679.90; Pure PA: Support-to-Resistance polarity flip @ 9688.77; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [3038.39-3053.41] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3028.53
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2123.33-2146.14] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2183.07; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 90288.77 (2-candle hold); POI: M15 BULLISH_FVG [90322.75-90337.51] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [90466.06-90658.54] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 90339.26; Pure PA: Support-to-Resistance polarity flip @ 90322.20; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 117087.05 (2-candle hold); POI: M15 BULLISH_IFVG [116560.32-116909.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 117113.24; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [71865.12-73717.84] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 72229.39; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 41754.90 (2-candle hold); POI: H4 BULLISH_FVG [41226.92-41544.67] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 41226.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 438.64; POI: H4 BULLISH_IFVG [402.39-418.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [440.48-441.86] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 436.97; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=1.61, H4 conf=0.83); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.80R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [15926.81-15992.75] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16078.75-16085.76] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16021.38; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.40R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5525.10 (4-candle hold); POI: H4 BULLISH_FVG [5500.05-5516.30] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5500.05; Pure PA: Support-to-Resistance polarity flip @ 5511.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

