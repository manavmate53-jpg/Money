# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 19:07:27 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `39` W+L trades (`23W / 16L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.59** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.19**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`CRASH1000`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.2 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.46`** | **1.46%** of $100 equity |
| **Required Margin** | `$1.11` | Leverage 1:1000 |
| **Entry Zone** | **`5559.38 - 5561.09`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`5566.70`** | 7.32 points distance |
| **Take Profit 1 (TP1)** | **`5541.08`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`5529.57`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`5552.06 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.1 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 5541.63 (2-candle hold)
- POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED)
- POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED)
- Pure PA: Support-to-Resistance polarity flip @ 5545.91
- k-NN Analogs (k=20): 55.0% win rate, +0.81R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine the break-even and profit-lock trailing logic to prevent premature truncation of winning trades when price action shows clean macro momentum continuation.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 3170.19 (4-candle hold); POI: H4 BULLISH_IFVG [3138.17-3156.98] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3152.28; Pure PA: Support-to-Resistance polarity flip @ 3226.23; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.16R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 26.14 (3-candle hold); POI: M15 BULLISH_OB [25.79-26.07] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [26.72-26.80] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 26.14; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [964019.23-966158.07] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 974902.17; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [234765.17-236270.50] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [236607.09-237030.31] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9725.68 (3-candle hold); POI: H1 BULLISH_OB [9691.94-9716.89] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9718.33-9718.38] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9702.33; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [2916.87-2984.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2779.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 2155.55; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2136.21; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 88615.18 (5-candle hold); POI: H4 BEARISH_FVG [88863.50-88924.45] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [115462.63-115735.38] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 118342.25 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 115750.83; Pure PA: Support-to-Resistance polarity flip @ 116213.01
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 68298.58; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 69006.46; POI: H4 BEARISH_OB [70123.99-71356.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 68257.17; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDH swept at 42937.13 (4-candle hold); M15 MSS: Bearish body close shift below 42833.82; POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42937.13-43893.80] (NO_IDM_NEEDED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [488.74-492.05] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [508.15-522.35] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 489.79; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 16395.86; POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [16385.93-16406.52] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16361.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

