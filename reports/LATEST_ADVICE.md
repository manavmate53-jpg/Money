# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-10 22:12:37 UTC***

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
| **Recommended Lot Size** | **`0.05 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.26`** | **1.26%** of $100 equity |
| **Required Margin** | `$0.13` | Leverage 1:1000 |
| **Entry Zone** | **`2553.93 - 2559.81`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2579.14`** | 25.21 points distance |
| **Take Profit 1 (TP1)** | **`2490.90`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2453.09`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2528.72 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: H1 BULLISH_IFVG [2542.71-2562.56] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_OB [2623.41-2692.43] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 2555.72
- k-NN Analogs (k=20): 55.0% win rate, +0.84R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the break-even and profit-locking mechanism to allow price at least 1.0R of unhindered expansion before activating tight structural trailing stops.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BEARISH_BREAKER [3082.58-3167.82] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3082.58
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 26.15 (4-candle hold); POI: H1 BULLISH_IFVG [25.73-25.83] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [982616.13-983983.21] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 235039.08 (3-candle hold); Liquidity Watch: P4HH wicked at 237053.89; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [238392.34-239340.44] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 238744.91; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: BSL swept at 9794.88 (2-candle hold); POI: H4 BULLISH_FVG [9760.55-9790.09] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9794.88-9797.06] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9791.09; Pure PA: Support-to-Resistance polarity flip @ 9797.06; MACRO_INVALIDATED: BEARISH entry zone [9804.31-9807.06] reaches/exceeds H4 invalidation 9717.29
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2328.00-2442.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2464.90-2600.04] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2392.12; Pure PA: Support-to-Resistance polarity flip @ 2464.90; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 88603.90; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [88527.59-88675.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88617.55
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [121695.84-123424.13] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120513.62; Pure PA: Support-to-Resistance polarity flip @ 121101.81
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 65989.72 (3-candle hold); M15 MSS: Bullish body close shift above 66079.08; POI: M15 BULLISH_IFVG [65639.87-65721.67] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 65989.72; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 44093.01 (3-candle hold); M15 MSS: Bearish body close shift below 43465.57; POI: H4 BULLISH_IFVG [43141.20-43572.46] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [43868.36-44455.94] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 43023.94; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 509.35 (4-candle hold); POI: H1 BULLISH_IFVG [497.84-501.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [495.15-507.96] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 498.48; Pure PA: Support-to-Resistance polarity flip @ 510.80; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16127.27-16197.55] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16108.52; Candlestick Trigger: BULLISH_PIN_BAR; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=0.72, H4 conf=0.72); k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.64R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 5576.29 (2-candle hold); Inducement Warning: Unswept IDM at 5545.118 resting in front of Bullish POI; POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5555.74; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

