# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-11 01:42:42 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 20/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `56` W+L trades (`33W / 23L / 7BE`)
- **Rolling Win Rate**: **58.9%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.16**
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
| **Recommended Lot Size** | **`0.07 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.39`** | **1.39%** of $100 equity |
| **Required Margin** | `$0.18` | Leverage 1:1000 |
| **Entry Zone** | **`2515.86 - 2520.50`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2535.76`** | 19.90 points distance |
| **Take Profit 1 (TP1)** | **`2466.11`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2436.26`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2495.96 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.4 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H4 BEARISH_FVG [2603.01-2623.41] (CLEAR_DIRECT_POI)
- Pure PA: Support-to-Resistance polarity flip @ 2526.93
- k-NN Analogs (k=20): 60.0% win rate, +0.92R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the break-even and profit-locking mechanism to allow price at least 1.0R of unhindered expansion before activating tight structural trailing stops.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BEARISH_BREAKER [3082.58-3167.82] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3082.58
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 25.47 (3-candle hold); POI: H1 BULLISH_BREAKER [25.30-25.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.24R <= +0.15R)
- **1HZ25V**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 983909.04; POI: H4 BULLISH_FVG [975865.76-978034.97] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 986913.59; MACRO_INVALIDATED: BEARISH SL 989168.56 sits beyond H4 invalidation 986913.59
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 238202.39 (4-candle hold); POI: H4 BULLISH_IFVG [237053.89-237483.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [238392.34-239340.44] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 237053.89; Pure PA: Support-to-Resistance polarity flip @ 238744.91; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 9828.92; awaiting 2-candle hold; POI: H4 BULLISH_FVG [9760.55-9790.09] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9816.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 2369.01; POI: H4 BULLISH_OB [2298.10-2349.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2415.95-2464.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2366.94; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 88364.23; awaiting 3-candle hold; Liquidity: BSL swept at 88464.24 (4-candle hold); M15 MSS: Bearish body close shift below 88556.71; POI: H1 BULLISH_OB [88149.99-88304.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 88411.10; Pure PA: Support-to-Resistance polarity flip @ 88513.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 120513.62 (2-candle hold); POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120055.73; Pure PA: Support-to-Resistance polarity flip @ 121093.03; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [66447.32-66538.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 66390.37; Pure PA: Support-to-Resistance polarity flip @ 67348.74
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 44455.94; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 43810.06; POI: H4 BULLISH_IFVG [43667.39-43893.80] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 502.37 (3-candle hold); POI: H1 BULLISH_IFVG [490.95-497.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [495.15-507.96] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 498.28; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (1 H1 bars): Single-candle range spike 3.39x > 3.0x ATR_14
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5586.77 (5-candle hold); Inducement Warning: Unswept IDM at 5545.118 resting in front of Bullish POI; POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5576.29; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

