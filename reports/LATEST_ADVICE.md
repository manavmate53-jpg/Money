# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 12:18:29 UTC***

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
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`1.92 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`30.95 - 31.07`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`31.47`** | 0.52 points distance |
| **Take Profit 1 (TP1)** | **`29.65`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`28.87`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`30.43 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- M15 MSS: Bearish body close shift below 32.98
- POI: H4 BEARISH_OB [32.42-33.52] (CLEAR_DIRECT_POI)
- k-NN Analogs (k=20): 75.0% win rate, +1.62R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 3776.75 (3-candle hold); POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3889.73-3997.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3807.09; Pure PA: Support-to-Resistance polarity flip @ 3789.79; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [951883.98-956461.18] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [959652.15-962934.45] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 238118.71 (2-candle hold); POI: H4 BULLISH_FVG [234640.33-237077.39] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 235209.83
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [9712.27-9718.06] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9722.62; Pure PA: Support-to-Resistance polarity flip @ 9723.71; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2978.20; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [3043.54-3056.68] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=2.11, H4 conf=0.70); k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 30.43 pt SL risks $6.09 (6.1%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity: EQL swept at 89361.57 (4-candle hold); Liquidity: P4HH swept at 89422.82 (2-candle hold); POI: H4 BULLISH_IFVG [89192.77-89331.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89245.29; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.29R <= +0.15R)
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 508.42 pt SL (x1.50 Jump gap buffer=762.63 pt) risks $7.63 (7.6%), exceeding $2.00 hard cap.
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 570.85 pt SL (x1.50 Jump gap buffer=856.28 pt) risks $8.56 (8.6%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 42830.25 (2-candle hold); POI: H1 BULLISH_IFVG [42584.75-42632.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 42569.06; Pure PA: Support-to-Resistance polarity flip @ 42517.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [347.48-350.20] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [351.95-353.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 356.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 15765.69; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15660.82-15668.19] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 15645.93; Pure PA: Support-to-Resistance polarity flip @ 15714.48; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5609.08 (4-candle hold); POI: H1 BULLISH_IFVG [5577.47-5594.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Pure PA: Support-to-Resistance polarity flip @ 5609.08; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

