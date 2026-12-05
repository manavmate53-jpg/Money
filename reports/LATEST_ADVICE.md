# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-05 19:52:56 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `35` W+L trades (`22W / 13L / 7BE`)
- **Rolling Win Rate**: **62.9%**
- **Profit Factor**: **0.69** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.34**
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
| **Dollar Risk ($)** | **`$1.39`** | **1.39%** of $100 equity |
| **Required Margin** | `$0.14` | Leverage 1:1000 |
| **Entry Zone** | **`2889.70 - 2896.18`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2917.45`** | 27.75 points distance |
| **Take Profit 1 (TP1)** | **`2820.32`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2778.70`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2861.95 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bearish LL/LH structure progression
- POI: M15 BULLISH_OB [2850.92-2874.14] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_FVG [2890.18-2897.49] (NO_IDM_NEEDED)
- Pure PA: Support-to-Resistance polarity flip @ 2882.60
- Candlestick Trigger: BULLISH_PIN_BAR
- k-NN Analogs (k=20): 60.0% win rate, +0.67R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the trailing stop-loss ratcheting algorithm to delay profit-lock activation until price surpasses 1.0R to prevent premature exits on strong directional momentum.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [3190.27-3226.23] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3158.15; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 28.74 (4-candle hold); POI: H1 BULLISH_FVG [28.11-28.37] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [28.64-29.17] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 962456.05 (3-candle hold); POI: H1 BULLISH_OB [956770.59-960428.40] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 964019.23; Pure PA: Support-to-Resistance polarity flip @ 962705.31; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1616.51 pt SL risks $8.08 (8.1%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 9701.37; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [9687.42-9690.96] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 9778.31 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 9702.33
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2234.40 (2-candle hold); POI: H4 BULLISH_IFVG [2222.50-2244.17] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2222.50; Pure PA: Support-to-Resistance polarity flip @ 2244.17; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 89711.60; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [89731.64-90039.99] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [90261.10-90674.54] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [115462.63-115735.38] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 115248.25
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BEARISH_OB [69535.63-70606.65] (NO_IDM_NEEDED); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [41754.24-42126.69] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42460.77
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 449.74; POI: H4 BULLISH_IFVG [427.30-440.67] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [449.41-451.74] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=20.0% < 52% or avg_r=-0.30R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [15989.52-16117.12] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [16183.80-16183.99] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 16127.27; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5558.14 (2-candle hold); POI: H4 BULLISH_FVG [5500.05-5516.30] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5556.82; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

