# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-06 07:52:48 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 15/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `38` W+L trades (`22W / 16L / 7BE`)
- **Rolling Win Rate**: **57.9%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.88**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3090.50; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [3066.65-3077.84] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3138.17-3156.98] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3083.27; Pure PA: Support-to-Resistance polarity flip @ 3075.87; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=45.0% < 52% or avg_r=+0.57R <= +0.15R)
- JD100: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [27.59-28.26] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.26; Candlestick Trigger: BULLISH_PIN_BAR
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=30.0% < 52% or avg_r=+0.05R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 241998.59 (5-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [238476.16-239510.10] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require an explicit M15 candle close below the inducement level prior to filling limit pullback orders on synthetic jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3090.50; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [3066.65-3077.84] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3138.17-3156.98] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3083.27; Pure PA: Support-to-Resistance polarity flip @ 3075.87; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=45.0% < 52% or avg_r=+0.57R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [27.59-28.26] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 27.26; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [964019.23-966158.07] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=30.0% < 52% or avg_r=+0.05R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 241998.59 (5-candle hold); POI: H4 BULLISH_IFVG [232995.96-233939.83] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [238476.16-239510.10] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 236251.06; Pure PA: Support-to-Resistance polarity flip @ 238435.60; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9725.68 (4-candle hold); POI: H4 BULLISH_IFVG [9687.42-9690.96] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [9712.49-9728.26] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9725.68; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.05 on 1HZ75V with 49.37 pt SL risks $2.47 (2.5%), exceeding $2.00 hard cap.
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2165.46; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2123.33-2146.14] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2156.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [89502.78-89600.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [89602.66-89750.15] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89674.09; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.64R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 116380.57 (4-candle hold); POI: H4 BULLISH_IFVG [116277.15-116436.74] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 118342.25 resting in front of Bearish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 117113.24; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BEARISH_FVG [68725.59-70143.69] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 69107.69; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.23R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [41756.20-43016.63] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [43813.99-44093.18] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [469.78-476.15] (NO_IDM_NEEDED); Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=1.64, H4 conf=0.88); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.40R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 16274.73 (2-candle hold); POI: H4 BULLISH_FVG [16127.27-16197.55] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [16274.73-16306.09] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5500.05-5516.30] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5525.10; Pure PA: Support-to-Resistance polarity flip @ 5543.36; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

