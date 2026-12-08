# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-08 07:47:55 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `47` W+L trades (`27W / 20L / 7BE`)
- **Rolling Win Rate**: **57.4%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.1%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.12**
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
| **Recommended Lot Size** | **`2.63 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.06` | Leverage 1:1000 |
| **Entry Zone** | **`23.92 - 24.05`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`24.30`** | 0.38 points distance |
| **Take Profit 1 (TP1)** | **`22.78`** | Planned R:R: **1:3.0** |
| **Take Profit 2 (TP2)** | **`22.21`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`23.54 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.9 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity Watch: SSL wicked at 23.77; awaiting 3-candle hold
- Structure: Bearish LL/LH structure progression
- POI: H1 BULLISH_IFVG [23.59-24.00] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_FVG [24.41-24.95] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 23.88
- Pure PA: Support-to-Resistance polarity flip @ 23.96
- k-NN Analogs (k=20): 55.0% win rate, +0.41R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict position sizing caps limiting utilized margin per trade to a maximum of 0.5% of total fund equity to mitigate jump index gap risks, and widen trailing activation thresholds to let winning trades develop toward their full planned R:R targets.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 3254.57 (3-candle hold); Liquidity: EQH swept at 3286.91 (4-candle hold); POI: H4 BULLISH_IFVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [3310.02-3359.98] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3209.94; Pure PA: Support-to-Resistance polarity flip @ 3256.55; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 997124.46 (4-candle hold); POI: H4 BULLISH_FVG [991533.51-994166.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [998851.39-1001053.23] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 998669.82; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 247320.24 (4-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [246302.88-246403.38] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9732.00 (3-candle hold); M15 MSS: Bearish body close shift below 9749.85; POI: H4 BULLISH_OB [9682.88-9711.58] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9748.53-9753.05] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9732.77; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: MACRO_INVALIDATED: Liquidity: PDL swept at 2674.43 (4-candle hold); POI: H4 BULLISH_FVG [2644.29-2651.40] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2718.28-2756.85] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2681.77; Pure PA: Support-to-Resistance polarity flip @ 2692.86; MACRO_INVALIDATED: BULLISH entry zone [2661.78-2667.29] reaches/falls below H4 invalidation 2756.85
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [2236.01-2373.90] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: RISK_CAP_EXCEEDED: Risk $1.77 exceeds live advisor $1.50 (1.5%) ceiling
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 397.45 pt SL (x1.50 Jump gap buffer=596.17 pt) risks $5.96 (6.0%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 67779.88 (2-candle hold); POI: H1 BULLISH_IFVG [67546.07-67561.01] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [67991.97-69879.56] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 68264.20; Pure PA: Support-to-Resistance polarity flip @ 67991.97; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [41754.24-42126.69] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 5.82 pt SL risks $2.91 (2.9%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16435.35 (2-candle hold); POI: M15 BULLISH_FVG [16392.78-16437.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [16422.99-16494.06] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16397.74; Pure PA: Support-to-Resistance polarity flip @ 16447.89; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 5529.10; POI: H4 BULLISH_IFVG [5542.90-5545.91] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5532.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

