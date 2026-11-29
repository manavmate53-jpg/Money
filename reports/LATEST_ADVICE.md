# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-29 14:03:51 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 8/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `4` W+L trades (`0W / 4L / 7BE`)
- **Rolling Win Rate**: **0.0%**
- **Profit Factor**: **0.00** (Target: $\ge 1.50$)
- **Max Drawdown**: **4.5%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.45**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BEARISH**
- **Market Regime**: `ROTATIONAL_RANGE`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Liquidity Raid: P4HH Swept + 2-Bar Hold*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`1.88 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.49`** | **1.49%** of $100 equity |
| **Required Margin** | `$0.07` | Leverage 1:1000 |
| **Entry Zone** | **`37.27 - 37.37`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`37.80`** | 0.53 points distance |
| **Take Profit 1 (TP1)** | **`35.95`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`35.11`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`36.74 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.5 hours (2 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Liquidity: P4HH swept at 37.63 (2-candle hold)
- POI: H4 BULLISH_FVG [36.40-36.58] (NO_IDM_NEEDED)
- POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 36.71
- Pure PA: Support-to-Resistance polarity flip @ 37.52
- Candlestick Trigger: BEARISH_PIN_BAR
- k-NN Analogs (k=20): 45.0% win rate, +0.67R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD75.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Anti-Revenge Shield: Blocked re-entry on JD75 (0.8h < 2.0h post-SL cooldown)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 934300.03 (3-candle hold); POI: H4 BULLISH_IFVG [928912.69-933144.45] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [933116.86-933383.78] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 934022.70; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 231826.74 (4-candle hold); M15 MSS: Bullish body close shift above 230370.22; POI: H4 BULLISH_IFVG [230959.97-231809.32] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [234263.21-234820.81] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 230370.22; Pure PA: Support-to-Resistance polarity flip @ 234660.90; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9726.10 (2-candle hold); Liquidity: EQH swept at 9737.07 (3-candle hold); POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 3406.83 (4-candle hold); POI: H4 BULLISH_IFVG [3293.04-3305.34] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3452.67-3496.75] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3346.71; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 1935.52 (4-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1935.52-2028.89] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 89233.83; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89567.26-89621.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 89396.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [120064.99-120844.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [121740.40-121926.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 121175.21; Pure PA: Support-to-Resistance polarity flip @ 121926.72; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 580.11 pt SL (x1.50 Jump gap buffer=870.17 pt) risks $8.70 (8.7%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDL swept at 43173.79 (2-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [43861.37-44844.65] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 43394.08; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [364.37-381.76] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [378.64-379.32] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 370.64
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [15597.23-15611.31] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [15657.46-15810.37] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15657.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Anti-Revenge Shield: Blocked re-entry on CRASH1000 (1.3h < 2.0h post-SL cooldown)

