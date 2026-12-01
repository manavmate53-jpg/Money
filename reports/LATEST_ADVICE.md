# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-01 13:33:24 UTC***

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
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`2997.44 - 3004.46`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`3027.51`** | 30.07 points distance |
| **Take Profit 1 (TP1)** | **`2922.26`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2877.16`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2967.37 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: P4HL wicked at 2978.20; awaiting 2-candle hold
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_IFVG [2981.01-2983.64] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [3043.54-3056.68] (NO_IDM_NEEDED)
- k-NN Analogs (k=20): 75.0% win rate, +1.62R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Reinforce SMC_ICT weighting on JD75 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [3727.58-3738.59] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3775.07-3788.29] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3789.79
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 30.42 (4-candle hold); POI: M15 BULLISH_FVG [30.55-30.72] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [32.42-33.52] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 963125.10 (2-candle hold); POI: H1 BULLISH_OB [951883.98-956461.18] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 235778.27 (2-candle hold); POI: H4 BULLISH_FVG [234640.33-234965.90] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [236898.97-238118.71] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 235209.83; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9717.80 (4-candle hold); POI: H1 BULLISH_IFVG [9718.25-9722.13] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9722.62-9738.86] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9737.88; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2033.30 (2-candle hold); M15 MSS: Bullish body close shift above 1982.32; POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 1997.82; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 89361.57; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [89192.77-89331.57] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [89331.57-89639.30] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89245.29; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=15.0% < 42% or avg_r=-0.47R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BEARISH_OB [119564.36-122852.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 119746.57; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 617.04 pt SL (x1.50 Jump gap buffer=925.56 pt) risks $9.26 (9.3%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42175.87 (3-candle hold); POI: M15 BULLISH_IFVG [42410.05-42416.16] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [42527.79-42775.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42569.06; Pure PA: Support-to-Resistance polarity flip @ 42517.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 353.74; POI: M15 BULLISH_IFVG [351.62-352.25] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [359.43-365.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 353.87; Pure PA: Support-to-Resistance polarity flip @ 356.86; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [15629.91-15638.31] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [15660.82-15668.19] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 15645.93; Pure PA: Support-to-Resistance polarity flip @ 15714.48
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 5609.08; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5577.47-5594.85] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5612.07-5644.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5614.35; Pure PA: Support-to-Resistance polarity flip @ 5609.08; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)

