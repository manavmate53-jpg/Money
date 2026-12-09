# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-09 15:05:38 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 18/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `52` W+L trades (`31W / 21L / 7BE`)
- **Rolling Win Rate**: **59.6%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.23**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: PDH Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.5 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`25.16 - 25.28`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`25.56`** | 0.40 points distance |
| **Take Profit 1 (TP1)** | **`23.96`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`23.77`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`24.76 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.0 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: PDH swept at 25.26 (3-candle hold)
- POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 24.91
- k-NN Analogs (k=20): 55.0% win rate, +0.41R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the M15 pullback entry threshold and require wider confirmation candles when trading against higher timeframe macro downtrends.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [3254.31-3286.73] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3264.48; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 995201.16 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [1005550.94-1005779.80] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Candlestick Trigger: BEARISH_PIN_BAR
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [241710.57-243352.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [244312.01-245241.36] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 243839.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9717.29-9751.23] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9771.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2804.56 (2-candle hold); POI: H4 BULLISH_IFVG [2776.67-2779.92] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2801.76-2824.94] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2791.26; Pure PA: Support-to-Resistance polarity flip @ 2801.03; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2372.11 (4-candle hold); POI: H4 BULLISH_OB [2274.95-2340.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [2368.95-2371.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2340.89; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 88464.24; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 88401.95; POI: H1 BULLISH_OB [88149.99-88304.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [88584.27-88675.16] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 88411.10; Pure PA: Support-to-Resistance polarity flip @ 88599.84; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [121695.84-123424.13] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [123425.90-124257.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 122826.73; Pure PA: Support-to-Resistance polarity flip @ 123425.90; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 66132.72 (2-candle hold); POI: M15 BULLISH_IFVG [66189.47-66244.59] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [67641.78-69464.42] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 66924.06; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 42619.78 (2-candle hold); POI: H4 BULLISH_FVG [41695.87-41790.49] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [42459.83-42813.70] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42193.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 511.27 (2-candle hold); M15 MSS: Bullish body close shift above 513.59; POI: H4 BULLISH_BREAKER [502.18-514.55] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 516.46 resting in front of Bearish POI; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16217.84; Pure PA: Support-to-Resistance polarity flip @ 16252.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5529.96 (2-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5581.73-5615.19] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5555.60; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

