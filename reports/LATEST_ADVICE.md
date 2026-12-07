# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 19:12:35 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `46` W+L trades (`26W / 20L / 7BE`)
- **Rolling Win Rate**: **56.5%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.1%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.96**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD75`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: SSL Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.03 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.49`** | **1.49%** of $100 equity |
| **Required Margin** | `$0.10` | Leverage 1:1000 |
| **Entry Zone** | **`3272.75 - 3283.77`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3250.72`** | 33.05 points distance |
| **Take Profit 1 (TP1)** | **`3366.40`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`3369.25`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3316.82 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: SSL swept at 3276.11 (3-candle hold)
- Liquidity Watch: EQH wicked at 3286.91; awaiting 3-candle hold
- POI: H4 BULLISH_IFVG [3190.27-3226.23] (CLEAR_DIRECT_POI)
- POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED)
- Pure PA: Support-to-Resistance polarity flip @ 3276.11
- k-NN Analogs (k=20): 60.0% win rate, +0.88R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict maximum position sizing parameters and mandate M15 inducement sweep confirmation prior to POI limit execution.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD100**: H1_M15_UNALIGNED: POI: M15 BULLISH_OB [23.77-24.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 25.00
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1002609.35 (2-candle hold); POI: H4 BULLISH_FVG [991533.51-994166.09] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 239340.44 (3-candle hold); POI: H4 BULLISH_FVG [234765.17-236270.50] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [241939.50-242748.46] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 238884.23; Pure PA: Support-to-Resistance polarity flip @ 240359.72; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [9738.72-9747.28] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9751.15-9752.04] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9732.77; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [2589.66-2600.38] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 2756.85 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2626.53
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2184.89-2247.48] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDL swept at 88607.97 (4-candle hold); POI: H1 BULLISH_FVG [88504.00-88624.40] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [88721.17-88799.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88749.07; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [117168.36-118061.30] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [120080.23-120994.06] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 67991.97 (4-candle hold); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 68037.93; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 41767.36; POI: H4 BEARISH_IFVG [41754.24-42126.69] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 41838.26; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [488.74-492.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [498.96-505.70] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 489.79; Pure PA: Support-to-Resistance polarity flip @ 496.39; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 16322.12 (4-candle hold); POI: H1 BULLISH_IFVG [16337.91-16353.34] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [16392.44-16409.40] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16361.97; Pure PA: Support-to-Resistance polarity flip @ 16409.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5500.05-5516.30] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5510.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

