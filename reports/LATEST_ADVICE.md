# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 12:27:11 UTC***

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
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *Emir Gams: Strict Bearish One-Time Framing (LL+LH+LC)*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`1.85 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`30.94 - 31.07`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`31.48`** | 0.54 points distance |
| **Take Profit 1 (TP1)** | **`29.59`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`28.78`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`30.40 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- M15 MSS: Bearish body close shift below 32.98
- POI: H4 BEARISH_OB [32.42-33.52] (CLEAR_DIRECT_POI)
- Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- k-NN Analogs (k=20): 65.0% win rate, +1.27R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 3776.75 (3-candle hold); POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 3789.79; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 960951.07; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 958516.65; POI: H1 BULLISH_OB [951883.98-956461.18] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [959652.15-962934.45] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 238118.71 (2-candle hold); POI: H4 BULLISH_FVG [234640.33-236358.41] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [237227.14-238118.71] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 235209.83; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [9712.27-9713.64] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9711.02; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2978.20; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [3043.54-3056.68] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.00, H4 conf=0.70); k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2002.16; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 1982.32; POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1964.01-2018.67] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1982.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 89422.82 (2-candle hold); POI: H4 BULLISH_IFVG [89192.77-89331.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89245.29; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [119923.31-120856.15] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120396.85; Pure PA: Support-to-Resistance polarity flip @ 121091.20
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 594.44 pt SL (x1.50 Jump gap buffer=891.66 pt) risks $8.92 (8.9%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 42830.25 (2-candle hold); POI: H1 BULLISH_IFVG [42584.75-42632.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 42753.80
- **R_100**: H1_M15_UNALIGNED: POI: M15 BULLISH_OB [347.48-350.20] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [351.95-353.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 351.97; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 15765.69; POI: H1 BULLISH_OB [15578.31-15624.51] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [15660.82-15668.19] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 15645.93; Pure PA: Support-to-Resistance polarity flip @ 15702.81; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5577.47-5594.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5609.08; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.30R <= +0.15R)

