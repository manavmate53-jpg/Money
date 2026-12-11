# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-11 00:08:00 UTC***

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
| **Recommended Lot Size** | **`0.06 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.38`** | **1.38%** of $100 equity |
| **Required Margin** | `$0.15` | Leverage 1:1000 |
| **Entry Zone** | **`2553.24 - 2558.62`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2576.31`** | 23.07 points distance |
| **Take Profit 1 (TP1)** | **`2495.56`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2460.96`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2530.17 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.7 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_OB [2513.98-2535.06] (IDM_SWEPT_CONFIRMED)
- POI: H4 BEARISH_FVG [2603.01-2623.41] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 2555.72
- Pure PA: Support-to-Resistance polarity flip @ 2553.50
- k-NN Analogs (k=20): 60.0% win rate, +0.93R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the break-even and profit-locking mechanism to allow price at least 1.0R of unhindered expansion before activating tight structural trailing stops.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BEARISH_BREAKER [3082.58-3167.82] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3082.58
- **JD100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 25.80 (3-candle hold); POI: H1 BULLISH_BREAKER [25.30-25.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 980948.73; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [975865.76-978034.97] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [982616.13-983983.21] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=15.0% < 55% or avg_r=-0.47R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [237837.92-238812.33] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 238059.43; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9797.06 (4-candle hold); POI: H4 BULLISH_FVG [9760.55-9790.09] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9816.81-9821.01] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9816.19; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [2298.10-2349.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2415.95-2464.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2385.11; Pure PA: Support-to-Resistance polarity flip @ 2366.94
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 88603.90; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [88527.59-88675.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 88678.29
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 121172.90 (4-candle hold); M15 MSS: Bearish body close shift below 120671.61; POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120055.73; Pure PA: Support-to-Resistance polarity flip @ 121101.81; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.22R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 65989.72 (2-candle hold); POI: H4 BULLISH_IFVG [66447.32-66538.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 67348.74; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 378.73 pt SL risks $3.79 (3.8%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 495.33 (4-candle hold); POI: H1 BULLISH_IFVG [490.95-497.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [495.15-507.96] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 498.48; Pure PA: Support-to-Resistance polarity flip @ 499.56; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 23.10 pt SL risks $4.62 (4.6%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5586.77 (4-candle hold); Inducement Warning: Unswept IDM at 5545.118 resting in front of Bullish POI; POI: H4 BEARISH_OB [5581.73-5615.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5555.74; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

