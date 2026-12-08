# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 05:47:52 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `46` W+L trades (`26W / 20L / 7BE`)
- **Rolling Win Rate**: **56.5%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.1%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.96**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 4-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.43 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.49`** | **1.49%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`24.16 - 24.28`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`24.57`** | 0.41 points distance |
| **Take Profit 1 (TP1)** | **`22.93`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`22.31`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`23.75 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **2.0 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 24.25 (4-candle hold)
- POI: H1 BULLISH_IFVG [23.59-24.00] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 23.96
- k-NN Analogs (k=20): 55.0% win rate, +0.52R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict maximum position sizing parameters and mandate M15 inducement sweep confirmation prior to POI limit execution.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 3339.90 (4-candle hold); POI: H4 BULLISH_IFVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [3310.02-3359.98] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 3209.94; Pure PA: Support-to-Resistance polarity flip @ 3256.55; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [3243.58-3254.38] reaches/exceeds H4 invalidation 3140.07
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2950.02 pt SL risks $14.75 (14.8%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 247320.24 (4-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 244685.87
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9759.03 (4-candle hold); POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [9757.39-9764.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9754.54; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2692.86 (2-candle hold); POI: H4 BULLISH_FVG [2644.29-2651.40] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2756.85 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2699.39; Pure PA: Support-to-Resistance polarity flip @ 2737.10; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2339.66 (2-candle hold); POI: H4 BULLISH_BREAKER [2236.01-2373.90] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2317.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 89071.40; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [88863.50-88924.45] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [89007.31-89510.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88892.47
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 121411.67 (4-candle hold); POI: H4 BULLISH_IFVG [120604.88-121091.20] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [67546.07-67561.01] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [67991.97-69879.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 68264.20; Pure PA: Support-to-Resistance polarity flip @ 68073.99
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [41754.24-42126.69] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 40799.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 477.93 (4-candle hold); POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [502.18-514.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 495.08; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16397.74 (3-candle hold); POI: H1 BULLISH_IFVG [16370.18-16389.14] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [16414.89-16512.70] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16368.38; Pure PA: Support-to-Resistance polarity flip @ 16409.40; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5491.53 (4-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 5521.13; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

