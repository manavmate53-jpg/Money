# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 05:07:12 UTC***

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
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.35`** | **1.35%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`3019.64 - 3025.95`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3046.68`** | 27.04 points distance |
| **Take Profit 1 (TP1)** | **`2952.04`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2911.48`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2992.60 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [3082.90-3093.53] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 50.0% win rate, +0.85R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [3802.25-3883.63] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3802.25; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 32.62 (5-candle hold); POI: H1 BULLISH_FVG [32.94-33.00] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [34.86-36.02] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2913.87 pt SL risks $14.57 (14.6%), exceeding $2.00 hard cap.
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1321.79 pt SL risks $6.61 (6.6%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9702.81 (2-candle hold); POI: M15 BULLISH_IFVG [9702.86-9704.45] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9711.02; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2032.29 (5-candle hold); POI: H1 BULLISH_IFVG [1979.18-1987.25] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [1964.01-2018.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1980.07; Pure PA: Support-to-Resistance polarity flip @ 1987.95; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 89051.50; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 89020.68; POI: H4 BULLISH_FVG [88559.96-88692.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89023.77; Pure PA: Support-to-Resistance polarity flip @ 89202.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 643.08 pt SL (x1.50 Jump gap buffer=964.62 pt) risks $9.65 (9.6%), exceeding $2.00 hard cap.
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 543.88 pt SL (x1.50 Jump gap buffer=815.82 pt) risks $8.16 (8.2%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 42517.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 355.86; POI: H1 BULLISH_FVG [351.95-354.81] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [359.43-365.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 353.87; Pure PA: Support-to-Resistance polarity flip @ 356.86; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15763.75; Pure PA: Support-to-Resistance polarity flip @ 15812.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 5610.35 (4-candle hold); POI: H1 BULLISH_BREAKER [5600.36-5614.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5644.88-5653.78] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

