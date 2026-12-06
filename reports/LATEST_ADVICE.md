# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 01:37:36 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `37` W+L trades (`22W / 15L / 7BE`)
- **Rolling Win Rate**: **59.5%**
- **Profit Factor**: **0.61** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.95**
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [3090.50-3107.68] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3075.87; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.31R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 29.07 (3-candle hold); POI: H1 BEARISH_IFVG [27.72-27.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.08; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 966146.51; awaiting 2-candle hold; Liquidity: P4HH swept at 970020.12 (3-candle hold); POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 964019.23; Pure PA: Support-to-Resistance polarity flip @ 968423.63; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [237856.45-238968.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Enforce mandatory ATR-based SL buffer multiplication and require a minimum of 3 structural confirmation candles after internal sweep before executing entries on Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [3090.50-3107.68] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3075.87; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.31R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 29.07 (3-candle hold); POI: H1 BEARISH_IFVG [27.72-27.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.08; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 966146.51; awaiting 2-candle hold; Liquidity: P4HH swept at 970020.12 (3-candle hold); POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [967349.60-974901.14] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 964019.23; Pure PA: Support-to-Resistance polarity flip @ 968423.63; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [237856.45-238968.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 9723.30; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [9687.42-9690.96] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [9727.26-9727.77] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9725.68; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 2849.63 (2-candle hold); M15 MSS: Bullish body close shift above 2844.99; POI: M15 BULLISH_OB [2825.61-2837.62] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 3263.54 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2850.92; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2276.53; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 2286.05; POI: H4 BULLISH_IFVG [2222.50-2244.17] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2240.64; Pure PA: Support-to-Resistance polarity flip @ 2304.45; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [89602.66-89750.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [90261.10-90674.54] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 89711.60; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 115567.10 (4-candle hold); POI: H1 BULLISH_IFVG [114940.06-114976.55] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [116529.27-116696.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 115379.03; Pure PA: Support-to-Resistance polarity flip @ 115248.25; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.74R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 70534.67 (2-candle hold); POI: M15 BULLISH_OB [70127.84-70786.20] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [71521.31-71715.87] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 70534.67; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [42937.13-44329.31] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [44056.81-45047.19] (IDM_SWEPT_CONFIRMED)
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 449.74; POI: H4 BULLISH_FVG [454.58-467.15] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.40R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 16318.67 (4-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [16236.65-16261.62] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 16173.43; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5579.82 (2-candle hold); POI: H4 BULLISH_FVG [5572.19-5573.01] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5556.82; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

