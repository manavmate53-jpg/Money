# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 14:27:52 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `50` W+L trades (`29W / 21L / 7BE`)
- **Rolling Win Rate**: **58.0%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.65**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: H1_BSL Swept + 3-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.27`** | **1.27%** of $100 equity |
| **Required Margin** | `$0.14` | Leverage 1:1000 |
| **Entry Zone** | **`2709.29 - 2715.22`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2734.70`** | 25.41 points distance |
| **Take Profit 1 (TP1)** | **`2645.77`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2626.53`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2683.88 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: H1_BSL swept at 2727.16 (3-candle hold)
- POI: H4 BULLISH_FVG [2644.29-2651.40] (CLEAR_DIRECT_POI)
- POI: H1 BEARISH_OB [2718.28-2756.85] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 2715.52
- Pure PA: Support-to-Resistance polarity flip @ 2737.10
- k-NN Analogs (k=20): 75.0% win rate, +1.29R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the break-even and profit-lock trailing stop logic to require at least a 1.0R displacement before clamping the stop loss, preventing premature exits on high-probability setups.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [3323.29-3348.05] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3304.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 24.57; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [24.44-24.57] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 24.31; Pure PA: Support-to-Resistance polarity flip @ 24.55
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [1001451.71-1002799.96] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1006010.77-1006277.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1469.62 pt SL risks $7.35 (7.3%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9772.37 (3-candle hold); POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9759.62; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2327.98 (2-candle hold); POI: H4 BULLISH_IFVG [2247.58-2304.45] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2355.52-2383.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2317.83; Pure PA: Support-to-Resistance polarity flip @ 2327.98; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 88406.98; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [88410.61-88500.39] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [88764.96-88891.97] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88697.27; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 121885.02; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [120604.88-121091.20] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 121657.40; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 66820.08 (3-candle hold); POI: H1 BULLISH_FVG [66864.19-67070.58] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [67991.97-69879.56] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 67239.79; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 39732.34 (5-candle hold); POI: H1 BULLISH_IFVG [40115.19-40252.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [40478.71-40587.87] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 40383.04; Pure PA: Support-to-Resistance polarity flip @ 40680.05; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [488.74-492.05] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 484.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [16269.00-16300.26] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [16328.79-16345.23] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16334.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5542.90-5545.91] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5544.98; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

