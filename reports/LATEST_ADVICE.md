# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 10:03:44 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `49` W+L trades (`28W / 21L / 7BE`)
- **Rolling Win Rate**: **57.1%**
- **Profit Factor**: **0.52** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.39**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.06 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.43`** | **1.43%** of $100 equity |
| **Required Margin** | `$0.16` | Leverage 1:1000 |
| **Entry Zone** | **`2725.15 - 2730.70`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2748.93`** | 23.78 points distance |
| **Take Profit 1 (TP1)** | **`2665.70`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2638.42`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2701.37 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 2720.92 (4-candle hold)
- POI: H4 BULLISH_FVG [2644.29-2651.40] (CLEAR_DIRECT_POI)
- POI: H1 BEARISH_OB [2718.28-2756.85] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 2715.52
- Pure PA: Support-to-Resistance polarity flip @ 2737.10
- k-NN Analogs (k=20): 75.0% win rate, +1.09R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Disallow early breakeven ratcheting before price reaches at least 1.0R expansion past the entry zone to prevent premature trade truncation.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: PDH swept at 3369.25 (3-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3447.21-3572.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3339.90; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [23.59-24.00] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 23.88; Pure PA: Support-to-Resistance polarity flip @ 24.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [998332.31-998751.31] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [998851.39-1001053.23] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 998669.82; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247837.50
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9768.28 (5-candle hold); POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9749.15-9751.42] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9752.72; Pure PA: Support-to-Resistance polarity flip @ 9749.67; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2378.29 (3-candle hold); POI: H4 BULLISH_BREAKER [2236.01-2373.90] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2376.99-2408.74] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2317.83; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 208.73 pt SL (x1.50 Jump gap buffer=313.09 pt) risks $3.13 (3.1%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 121657.40 (4-candle hold); POI: H4 BULLISH_IFVG [120604.88-121091.20] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 66924.06; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [67991.97-69879.56] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 66924.06; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [39732.34-40004.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [40383.04-40587.87] (NO_IDM_NEEDED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [502.18-514.55] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 488.21; Pure PA: Support-to-Resistance polarity flip @ 496.39; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16453.22 (4-candle hold); POI: H1 BULLISH_FVG [16392.78-16399.10] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [16422.99-16494.06] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16416.99; Pure PA: Support-to-Resistance polarity flip @ 16447.89; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 5549.99 (2-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5532.19; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

