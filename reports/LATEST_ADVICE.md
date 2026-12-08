# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 19:03:57 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 18/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `51` W+L trades (`30W / 21L / 7BE`)
- **Rolling Win Rate**: **58.8%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.94**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`1HZ75V`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.30`** | **1.3%** of $100 equity |
| **Required Margin** | `$0.14` | Leverage 1:1000 |
| **Entry Zone** | **`2724.35 - 2730.41`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2704.45`** | 25.96 points distance |
| **Take Profit 1 (TP1)** | **`2795.31`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2859.10`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2756.37 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bullish HH/HL structure progression
- POI: H4 BULLISH_FVG [2727.16-2749.88] (NO_IDM_NEEDED)
- POI: H4 BEARISH_OB [2779.92-2859.10] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 2756.85
- k-NN Analogs (k=20): 70.0% win rate, +1.11R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce strict multi-timeframe alignment checks prohibiting any long entries when H4 and Daily macro trends are distinctly bearish, regardless of local M15 inducement sweeps.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3260.24 (3-candle hold); M15 MSS: Bullish body close shift above 3313.53; POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3297.70-3326.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3304.01; Pure PA: Support-to-Resistance polarity flip @ 3302.99; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.91; Pure PA: Support-to-Resistance polarity flip @ 25.00; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 999836.54 (4-candle hold); POI: H1 BEARISH_IFVG [1001451.71-1002799.96] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 249032.07 (3-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [247696.24-248546.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247837.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9759.03 (2-candle hold); POI: H4 BULLISH_IFVG [9738.72-9747.28] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9763.78-9765.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9759.62; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2309.09 (3-candle hold); Liquidity: EQH swept at 2326.84 (2-candle hold); POI: H4 BULLISH_IFVG [2247.58-2304.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2317.83-2339.66] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2317.83; Pure PA: Support-to-Resistance polarity flip @ 2327.98; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 88310.54 (3-candle hold); POI: M15 BULLISH_IFVG [88432.18-88460.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [88764.96-88891.97] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88599.84; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 442.69 pt SL (x1.50 Jump gap buffer=664.04 pt) risks $6.64 (6.6%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [67991.97-69879.56] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 69181.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 41159.97 (3-candle hold); POI: H4 BULLISH_IFVG [40478.71-40587.87] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [41754.24-42126.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41401.46; Pure PA: Support-to-Resistance polarity flip @ 41973.11; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 9.25 pt SL risks $4.62 (4.6%), exceeding $2.00 hard cap.
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: P4HH swept at 16346.83 (2-candle hold); M15 MSS: Bullish body close shift above 16312.56; POI: H4 BULLISH_OB [16144.32-16274.73] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [16300.26-16353.62] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16362.52; MACRO_INVALIDATED: BEARISH entry zone [16334.31-16341.84] reaches/exceeds H4 invalidation 16269.00
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5542.90-5545.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5572.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

