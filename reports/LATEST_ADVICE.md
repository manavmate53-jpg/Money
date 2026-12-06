# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 18:47:40 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `39` W+L trades (`23W / 16L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.59** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.19**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.22 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`26.30 - 26.40`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`26.75`** | 0.45 points distance |
| **Take Profit 1 (TP1)** | **`25.18`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`24.50`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`25.85 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_FVG [26.00-26.31] (CLEAR_DIRECT_POI)
- POI: H1 BEARISH_IFVG [26.72-26.80] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 26.14
- Candlestick Trigger: BEARISH_ENGULFING
- k-NN Analogs (k=20): 55.0% win rate, +0.71R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine the break-even and profit-lock trailing logic to prevent premature truncation of winning trades when price action shows clean macro momentum continuation.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 3170.19 (4-candle hold); POI: H4 BULLISH_IFVG [3138.17-3156.98] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3133.19; Pure PA: Support-to-Resistance polarity flip @ 3226.23; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 975865.76 (2-candle hold); POI: H4 BULLISH_IFVG [964019.23-966158.07] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [974357.67-976563.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 971621.87; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [234765.17-236270.50] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [238476.16-239510.10] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9725.68 (4-candle hold); POI: H1 BULLISH_OB [9691.94-9716.89] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [9719.60-9720.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9702.33; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [2916.87-2984.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2809.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 2155.55; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2165.46; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 88675.45 (3-candle hold); POI: H4 BEARISH_FVG [88863.50-88924.45] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [115462.63-115735.38] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 118342.25 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 115750.83; Pure PA: Support-to-Resistance polarity flip @ 116213.01
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 69006.46; POI: H4 BEARISH_OB [70123.99-71356.53] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 43141.20 (3-candle hold); POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42937.13-43893.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 43572.46; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 512.73 (3-candle hold); POI: H4 BULLISH_FVG [488.74-492.05] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [498.96-505.70] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 489.79; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 54.83 pt SL risks $10.97 (11.0%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5545.91; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

