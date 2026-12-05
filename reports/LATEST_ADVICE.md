# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-05 00:07:17 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 14/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `33` W+L trades (`20W / 13L / 7BE`)
- **Rolling Win Rate**: **60.6%**
- **Profit Factor**: **0.65** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.88**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: BSL Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.25`** | **1.25%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`3076.25 - 3082.10`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3101.33`** | 25.08 points distance |
| **Take Profit 1 (TP1)** | **`3013.55`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3006.24`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3051.17 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.3 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: BSL swept at 3068.85 (2-candle hold)
- POI: H1 BULLISH_IFVG [3038.12-3090.33] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_OB [3122.56-3263.54] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 3030.05
- Pure PA: Support-to-Resistance polarity flip @ 3053.41
- Candlestick Trigger: BULLISH_PIN_BAR
- k-NN Analogs (k=20): 55.0% win rate, +0.93R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require an M15 candle close confirmation past the inducement level and enforce a minimum ATR buffer of 0.75 on all Jump Index stop-loss placements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 3170.19; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BEARISH_BREAKER [3176.80-3220.84] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3205.15; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 28.27 (4-candle hold); Liquidity Watch: P4HH wicked at 28.64; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [27.77-28.52] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [29.26-29.36] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 29.23; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 970829.23; POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [971371.17-974782.74] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 968739.41; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 230625.47; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [229014.72-229731.75] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [230661.48-231583.59] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 230984.84; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 9690.96; awaiting 2-candle hold; Liquidity: BSL swept at 9716.82 (4-candle hold); POI: H1 BULLISH_IFVG [9679.69-9688.17] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9700.82-9709.59] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9679.90; Pure PA: Support-to-Resistance polarity flip @ 9688.77; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 1898.4 resting in front of Bullish POI; POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2224.27; Pure PA: Support-to-Resistance polarity flip @ 2253.63
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 90544.06; POI: H1 BULLISH_FVG [90460.98-90467.11] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [90524.55-90793.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 90339.26; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [116560.32-116909.79] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 118342.25 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 117131.56
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 74300.85 (3-candle hold); Liquidity: PDH swept at 74491.30 (2-candle hold); POI: H4 BULLISH_BREAKER [72109.59-75214.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 73850.43; Pure PA: Support-to-Resistance polarity flip @ 74126.86; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [39915.91-39942.26] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 40743.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [402.39-418.64] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [427.30-440.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 428.44; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=25.0% < 52% or avg_r=-0.12R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16021.38 (2-candle hold); POI: H4 BULLISH_IFVG [15926.81-15992.75] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 15955.68; Pure PA: Support-to-Resistance polarity flip @ 16028.48; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5533.86-5541.16] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5533.86; Pure PA: Support-to-Resistance polarity flip @ 5546.22; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

