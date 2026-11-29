# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-29 18:32:59 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 8/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `8` W+L trades (`3W / 5L / 7BE`)
- **Rolling Win Rate**: **37.5%**
- **Profit Factor**: **0.29** (Target: $\ge 1.50$)
- **Max Drawdown**: **4.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.30**
- **Locked Profit Vault ("Profit Brought Home")**: **$0.00**

---

## 🎯 2. #1 RECOMMENDED INSTRUMENT
- **Instrument**: **`JD100`** *(Ranked #1 for $100 capital)*
- **Directional Bias**: **BULLISH**
- **Market Regime**: `DIRECTIONAL_TREND`
- **Primary Strategy**: `SMC_ICT`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`2.38 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$1.50`** | **1.5%** of $100 equity |
| **Required Margin** | `$0.09` | Leverage 1:1000 |
| **Entry Zone** | **`36.63 - 36.73`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`36.31`** | 0.42 points distance |
| **Take Profit 1 (TP1)** | **`37.78`** | Planned R:R: **1:2.5** |
| **Take Profit 2 (TP2)** | **`38.41`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`37.15 (+1.0R displacement)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **1.3 hours (1 bars)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- Structure: Bullish HH/HL structure progression
- POI: H4 BULLISH_FVG [36.40-36.58] (CLEAR_DIRECT_POI)
- POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI)
- Pure PA: Resistance-to-Support polarity flip @ 36.53
- Pure PA: Support-to-Resistance polarity flip @ 36.74
- k-NN Analogs (k=20): 60.0% win rate, +1.15R avg

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Reinforce SMC_ICT weighting on JD100 during current regime.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3859.75 (4-candle hold); POI: H1 BULLISH_IFVG [3819.63-3839.90] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [3846.78-3916.55] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3847.33; Pure PA: Support-to-Resistance polarity flip @ 3905.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [919114.79-928912.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 937875.63
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231413.99-231753.47] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 228486.75; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 11.54 pt SL risks $2.31 (2.3%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 3294.41 (2-candle hold); POI: H4 BULLISH_IFVG [3251.34-3278.59] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3317.45-3363.08] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 3294.41; Pure PA: Support-to-Resistance polarity flip @ 3305.34; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 1922.94; POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1935.52-2028.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1882.67; Pure PA: Support-to-Resistance polarity flip @ 1919.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 89224.69 (2-candle hold); M15 MSS: Bullish body close shift above 89229.62; POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89567.26-89621.49] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 89233.83; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 121616.35 (4-candle hold); POI: H1 BULLISH_BREAKER [120064.99-120844.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [122658.22-123823.79] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 121323.83; Pure PA: Support-to-Resistance polarity flip @ 121926.72; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD50 with 601.07 pt SL (x1.50 Jump gap buffer=901.61 pt) risks $9.02 (9.0%), exceeding $2.00 hard cap.
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 43277.12 (2-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42719.43-43342.95] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 43203.72; Pure PA: Support-to-Resistance polarity flip @ 43001.11; k-NN Analog Gate on R_75: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 356.55 (4-candle hold); POI: H1 BULLISH_OB [352.84-358.57] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [364.32-370.64] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 370.64; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 15648.50 (4-candle hold); Liquidity Watch: BSL wicked at 15697.08; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 15645.93; POI: H4 BULLISH_FVG [15417.45-15542.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15657.46-15810.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15660.82; Pure PA: Support-to-Resistance polarity flip @ 15690.43; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5627.82 (4-candle hold); POI: H1 BULLISH_IFVG [5577.06-5595.02] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [5627.82-5644.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5610.35; Pure PA: Support-to-Resistance polarity flip @ 5623.48; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.30R <= +0.15R)

