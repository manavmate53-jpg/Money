# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 04:12:24 UTC***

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
| **Dollar Risk ($)** | **`$1.34`** | **1.34%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`3070.13 - 3076.36`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3096.85`** | 26.72 points distance |
| **Take Profit 1 (TP1)** | **`3003.33`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2963.25`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`3043.41 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [3082.90-3093.53] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 3093.53
- k-NN Analogs (k=20): 50.0% win rate, +0.64R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*

### Next Best Backup Setup (Different Bucket — `JUMP_FAMILY`)
| Symbol | Bias | Entry Mode | Lot | Risk | Entry Zone | SL | TP1 | R:R |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `JD100` | BEARISH | `LIMIT_PULLBACK` | 2.08 | $1.50 | 33.70 - 33.81 | 34.18 | 32.50 | 1:2.5 |


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [3775.07-3802.25] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [3802.25-3883.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3807.09; Pure PA: Support-to-Resistance polarity flip @ 3836.69; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2909.74 pt SL risks $14.55 (14.5%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 232848.47; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [230959.97-231809.32] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [233523.03-233616.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 231347.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9704.48 (2-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9722.62-9738.86] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9723.71; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2032.29 (4-candle hold); POI: H1 BULLISH_IFVG [1979.18-1987.25] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [2004.61-2007.53] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1997.82; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: MACRO_INVALIDATED: Liquidity: PDL swept at 88925.55 (2-candle hold); M15 MSS: Bullish body close shift above 89020.68; POI: H4 BULLISH_FVG [88559.96-88692.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 89202.20; MACRO_INVALIDATED: BULLISH entry zone [88922.41-88955.79] reaches/falls below H4 invalidation 89312.81
- **JD25**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 119643.95 (5-candle hold); M15 MSS: Bullish body close shift above 120396.85; POI: H4 BULLISH_IFVG [122175.66-122658.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [122658.22-123823.79] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 121985.23; MACRO_INVALIDATED: BULLISH entry zone [122240.10-122365.50] reaches/falls below H4 invalidation 123800.53
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [77705.63-78159.92] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [78105.32-78968.51] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 78391.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [43001.11-43701.57] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 42517.65; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 347.47; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BEARISH_OB [359.43-365.88] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 356.86
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15657.46-15810.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15791.38; Pure PA: Support-to-Resistance polarity flip @ 15812.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5607.57-5617.01] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5644.88-5653.78] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

