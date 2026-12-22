# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-22 02:43:05 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 31/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `77` W+L trades (`46W / 31L / 7BE`)
- **Rolling Win Rate**: **59.7%**
- **Profit Factor**: **0.61** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.00**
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
| **Dollar Risk ($)** | **`$1.33`** | **1.33%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`2922.23 - 2931.09`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2948.82`** | 26.59 points distance |
| **Take Profit 1 (TP1)** | **`2842.46`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`2802.57`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2895.64 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.0 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: PDL wicked at 2907.93; awaiting 3-candle hold
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_OB [2899.88-2918.46] (NO_IDM_NEEDED)
- POI: H4 BEARISH_IFVG [2988.98-2997.44] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 2930.79
- k-NN Analogs (k=20): 60.0% win rate, +0.20R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Maintain strict adherence to the profit-lock stop-loss ratcheting mechanism on synthetic indices when initial expansion velocity stalls below 1.0R.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: M15 BULLISH_OB [2746.65-2788.02] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2875.89-2987.86] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2815.31; Candlestick Trigger: BULLISH_ENGULFING
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 26.18; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [25.51-26.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [26.52-26.56] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 26.75; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [997634.61-1003359.08] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1013694.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 248118.32 (4-candle hold); POI: M15 BULLISH_OB [245951.68-247107.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 247691.78; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9861.94 (5-candle hold); POI: H4 BULLISH_OB [9847.79-9877.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9884.97-9891.15] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9888.07; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [2020.92-2071.69] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [2098.83-2159.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2083.96; Pure PA: Support-to-Resistance polarity flip @ 2112.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [85331.61-85375.84] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85634.45; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 123447.54 (3-candle hold); Liquidity: EQH swept at 123741.12 (4-candle hold); POI: H4 BULLISH_OB [122016.54-123465.69] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [123705.58-123879.29] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 123464.04; Pure PA: Support-to-Resistance polarity flip @ 123733.21; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [56020.67-56958.03] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [56958.03-57284.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 56902.58; Pure PA: Support-to-Resistance polarity flip @ 56693.39
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42073.89 (2-candle hold); POI: H4 BULLISH_IFVG [41135.95-41817.70] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_BREAKER [42406.26-42742.50] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 41710.04; Pure PA: Support-to-Resistance polarity flip @ 42360.36; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 5.46 pt SL risks $2.73 (2.7%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [16298.18-16315.54] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16391.91; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5692.89-5700.24] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

