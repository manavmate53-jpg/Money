# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 09:33:17 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `44` W+L trades (`25W / 19L / 7BE`)
- **Rolling Win Rate**: **56.8%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.34**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: BSL Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.49 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.49`** | **1.49%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`27.45 - 27.59`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`27.85`** | 0.40 points distance |
| **Take Profit 1 (TP1)** | **`26.25`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`26.14`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`27.05 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: SSL swept at 27.40 (4-candle hold)
- Liquidity: BSL swept at 27.55 (3-candle hold)
- POI: H4 BULLISH_FVG [26.41-26.67] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [27.59-28.26] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 27.21
- Pure PA: Support-to-Resistance polarity flip @ 27.40
- k-NN Analogs (k=20): 60.0% win rate, +0.70R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Implement a trailing ATR buffer for break-even ratcheting to prevent premature stop-outs during minor synthetic index retracements while maintaining a minimum planned R:R of 3.0.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3190.27-3226.23] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3282.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [987192.90-988392.23] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 987709.63; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.41R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 242392.19 (3-candle hold); POI: H4 BULLISH_FVG [239463.25-239664.39] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [241301.80-241320.77] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 238884.23; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9735.36 (4-candle hold); POI: H1 BULLISH_OB [9691.94-9716.89] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9732.77-9747.28] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9702.33; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2674.43 (2-candle hold); POI: H1 BEARISH_OB [2718.28-2756.85] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2692.86; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2117.55 (4-candle hold); POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2123.33-2146.14] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2155.55; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [88863.50-88924.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 88749.07; Pure PA: Support-to-Resistance polarity flip @ 88715.89; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [115451.19-116740.32] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117074.46; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 68037.93 (2-candle hold); POI: H1 BEARISH_OB [68829.95-69665.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 68447.31; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 41865.87 (4-candle hold); Inducement Warning: Unswept IDM at 40887.6686 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [41754.24-42126.69] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 41754.24; Pure PA: Support-to-Resistance polarity flip @ 41973.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 503.39 (4-candle hold); POI: H1 BULLISH_OB [494.06-504.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [498.96-505.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 489.79; Pure PA: Support-to-Resistance polarity flip @ 501.78; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16421.25 (2-candle hold); POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16414.89-16512.70] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16421.25; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 5529.57 (2-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5532.19; Pure PA: Support-to-Resistance polarity flip @ 5545.91; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

