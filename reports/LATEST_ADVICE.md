# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-05 22:37:18 UTC***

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
- **Instrument**: **`STANDBY`** *(0/15 instruments passed all $100 execution gates)*
- **Directional Bias**: **NEUTRAL_NO_TRADE**
- **Market Regime**: `STANDBY_NO_ACTIONABLE_SETUP`
- **Primary Strategy**: `NONE`
- **Champion Rule Alignment**: *PrimeFX Pure Price-Action + Liquidity Playbook*

---

## 🎫 3. EXACT EXECUTION TICKET
| Parameter | Exact Value | Notes |
| :--- | :--- | :--- |
| **Recommended Lot Size** | **`0.0 lots`** | Granular nano-lot execution |
| **Dollar Risk ($)** | **`$0.00`** | **0.0%** of $100 equity |
| **Required Margin** | `$0.00` | Leverage 1:1000 |
| **Entry Zone** | **`STANDBY (0/15 Actionable Setups)`** | Structural ATR-calibrated entry band |
| **Stop Loss (SL)** | **`N/A (Standby)`** | 0.00 points distance |
| **Take Profit 1 (TP1)** | **`N/A (Standby)`** | Planned R:R: **N/A (No Active Setup)** |
| **Take Profit 2 (TP2)** | **`N/A (Standby)`** | Major liquidity pool |
| **Cover-Risk-to-Zero** | **`N/A (Standby)`** | Ratchet SL to `+0.25R` Profit-Lock at $+1.0R$ |
| **Estimated Hold Time** | **N/A (Awaiting Valid Entry)** | Based on $\text{ATR}_{14}$ velocity |

---

## 🔍 4. CONFLUENCE SIGNALS
- STEPINDEX: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [3138.17-3156.98] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3122.42; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 28.85; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [28.11-28.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [28.64-29.17] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 968380.38; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 964019.23; Pure PA: Support-to-Resistance polarity flip @ 968423.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 239810.14; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 238435.60; POI: H4 BULLISH_FVG [237170.56-237642.49] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [237856.45-238968.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the trailing stop-loss ratcheting algorithm to delay profit-lock activation until price surpasses 1.0R to prevent premature exits on strong directional momentum.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [3138.17-3156.98] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3122.42; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 28.85; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [28.11-28.37] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [28.64-29.17] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 968380.38; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 964019.23; Pure PA: Support-to-Resistance polarity flip @ 968423.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 239810.14; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 238435.60; POI: H4 BULLISH_FVG [237170.56-237642.49] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [237856.45-238968.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 236251.06; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9687.42-9690.96] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [9713.39-9725.68] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9702.33; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_BREAKER [2969.55-3026.44] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2882.60; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=3.47, H4 conf=0.74); k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=45.0% < 52% or avg_r=+0.46R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2222.50-2244.17] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2280.67; Pure PA: Support-to-Resistance polarity flip @ 2304.45; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 89889.26 (2-candle hold); POI: H4 BULLISH_FVG [89602.66-89750.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [90261.10-90674.54] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 90127.16; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [114940.06-115248.25] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 114891.90
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 69535.63 (3-candle hold); POI: H1 BULLISH_FVG [70023.13-70235.86] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [71521.31-71715.87] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 70534.67; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [41756.20-43016.63] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [44056.81-45047.19] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 449.74; POI: H4 BULLISH_BREAKER [440.67-452.29] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 15819.719 resting in front of Bullish POI; POI: M15 BEARISH_FVG [16339.10-16346.90] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5500.05-5516.30] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5556.82; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

