# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-13 05:56:46 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 22/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `61` W+L trades (`37W / 24L / 7BE`)
- **Rolling Win Rate**: **60.7%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.26**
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
| **Dollar Risk ($)** | **`$1.26`** | **1.26%** of $100 equity |
| **Required Margin** | `$0.13` | Leverage 1:1000 |
| **Entry Zone** | **`2638.32 - 2644.17`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`2619.06`** | 25.11 points distance |
| **Take Profit 1 (TP1)** | **`2706.95`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`2850.04`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`2669.28 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.6 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bullish HH/HL structure progression
- POI: H4 BULLISH_OB [2533.87-2597.75] (NO_IDM_NEEDED)
- POI: H4 BEARISH_OB [2623.41-2692.43] (IDM_SWEPT_CONFIRMED)
- Pure PA: Resistance-to-Support polarity flip @ 2627.85
- Candlestick Trigger: BULLISH_PIN_BAR
- k-NN Analogs (k=20): 70.0% win rate, +1.45R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce strict M15 candle close confirmation and displacement prior to POI limit order execution to prevent premature entry traps.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2925.40; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2914.82-2925.40] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [2953.65-3023.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2932.53; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Council Filter: Regime 'RANDOM_WALK_CHOP' blocked for JD100 by active_filters.json
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 980318.90; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [979865.23-980306.33] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [985081.73-993819.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 979492.56; Pure PA: Support-to-Resistance polarity flip @ 980306.33; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 238778.97 resting in front of Bullish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 9782.45 (4-candle hold); Liquidity Watch: BSL wicked at 9799.33; awaiting 2-candle hold; POI: H4 BULLISH_OB [9742.01-9787.63] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9798.65-9800.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9799.33; Pure PA: Support-to-Resistance polarity flip @ 9796.96; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2216.30 (4-candle hold); POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2274.95-2340.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2269.64; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 134.73 pt SL (x1.50 Jump gap buffer=202.09 pt) risks $2.02 (2.0%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [116823.55-117158.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 116542.68; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_FVG [64718.04-65065.16] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 64680.29
- **R_75**: H1_M15_UNALIGNED: Liquidity: BSL swept at 41772.83 (4-candle hold); POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [40953.69-41964.23] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 41357.07; Pure PA: Support-to-Resistance polarity flip @ 41964.23; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 478.87 (4-candle hold); POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [478.26-493.13] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 483.19; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 16255.32; awaiting 2-candle hold; POI: H4 BULLISH_OB [16087.06-16158.37] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16192.91; Candlestick Trigger: BEARISH_PIN_BAR
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [5564.32-5581.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [5600.46-5601.74] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5591.05; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

