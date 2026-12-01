# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 04:03:00 UTC***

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
| **Recommended Lot Size** | **`0.06 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.48`** | **1.48%** of $100 equity |
| **Required Margin** | `$0.19` | Leverage 1:1000 |
| **Entry Zone** | **`3085.33 - 3091.10`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3110.04`** | 24.71 points distance |
| **Take Profit 1 (TP1)** | **`3023.55`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2986.49`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3060.62 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [3082.90-3093.53] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 3093.53
- k-NN Analogs (k=20): 60.0% win rate, +0.99R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [3802.25-3883.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3807.09; Pure PA: Support-to-Resistance polarity flip @ 3836.69; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 32.72 (4-candle hold); M15 MSS: Bullish body close shift above 32.95; POI: H1 BULLISH_FVG [32.94-33.35] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [34.86-36.02] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2844.94 pt SL risks $14.22 (14.2%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [230959.97-231809.32] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [233523.03-233616.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 9704.48 (2-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9723.71; MACRO_INVALIDATED: BULLISH entry zone [9707.87-9710.92] reaches/falls below H4 invalidation 9710.72
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 41.64 pt SL risks $8.33 (8.3%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity: PDL swept at 88925.55 (2-candle hold); POI: H4 BULLISH_FVG [88559.96-88692.00] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [88925.55-89229.62] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 89139.55; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 119643.95 (5-candle hold); M15 MSS: Bullish body close shift above 120396.85; POI: H4 BULLISH_IFVG [122175.66-122658.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [122658.22-123823.79] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 122039.15; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 604.72 pt SL (x1.50 Jump gap buffer=907.08 pt) risks $9.07 (9.1%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 42517.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 347.47; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BEARISH_FVG [348.39-348.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 351.97
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15791.38; Pure PA: Support-to-Resistance polarity flip @ 15812.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5607.57-5617.01] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5644.88-5653.78] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

