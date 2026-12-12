# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-12 18:03:19 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 21/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `60` W+L trades (`36W / 24L / 7BE`)
- **Rolling Win Rate**: **60.0%**
- **Profit Factor**: **0.56** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.02**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HL Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.06 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.33`** | **1.33%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`2571.37 - 2576.54`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2554.37`** | 22.17 points distance |
| **Take Profit 1 (TP1)** | **`2631.97`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2692.43`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2598.71 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HL swept at 2575.55 (2-candle hold)
- POI: H4 BULLISH_OB [2451.02-2505.43] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_OB [2623.41-2692.43] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 2569.50
- k-NN Analogs (k=20): 55.0% win rate, +0.86R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine the break-even and profit-lock ratchet to require a full M15 candle close beyond the +1.0R threshold before engaging tight trailing protections, ensuring trades capture expansion targets.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2915.76; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BEARISH_BREAKER [2916.87-2951.05] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2915.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: EQH swept at 26.29 (3-candle hold); Inducement Warning: Unswept IDM at 25.1 resting in front of Bullish POI; POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 990323.07 (3-candle hold); M15 MSS: Bearish body close shift below 983850.53; POI: H4 BULLISH_IFVG [980883.30-982709.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 979492.56; Pure PA: Support-to-Resistance polarity flip @ 983850.53; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [237837.92-238059.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [241494.16-241541.62] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 238657.08; Pure PA: Support-to-Resistance polarity flip @ 240126.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9808.91 (3-candle hold); Inducement Warning: Unswept IDM at 9717.29 resting in front of Bullish POI; POI: H1 BEARISH_BREAKER [9806.73-9824.34] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9808.91; Pure PA: Support-to-Resistance polarity flip @ 9806.66; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2247.58-2304.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2288.93
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 88155.48; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [88199.40-88227.25] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [88275.21-88300.34] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88310.02; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [117168.36-118061.30] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=27.44, H4 conf=0.80); k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.64R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [65872.82-66003.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [67340.87-67480.79] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 65872.82; Pure PA: Support-to-Resistance polarity flip @ 66629.37; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 41338.15 (2-candle hold); POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [42427.35-43547.78] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40953.69; Pure PA: Support-to-Resistance polarity flip @ 41338.15; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_OB [484.74-493.45] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [492.46-496.13] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 493.03; Pure PA: Support-to-Resistance polarity flip @ 497.08; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 16072.30 (4-candle hold); M15 MSS: Bullish body close shift above 16120.05; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16133.67; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5564.32-5581.73] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5581.32; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

