# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 17:42:28 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `46` W+L trades (`26W / 20L / 7BE`)
- **Rolling Win Rate**: **56.5%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.1%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.96**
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3257.89 (3-candle hold); POI: H4 BULLISH_IFVG [3190.27-3226.23] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.53R <= +0.15R)
- JD100: H1_M15_UNALIGNED: POI: H4 BEARISH_OB [26.67-28.14] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 25.00; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [991533.51-994166.09] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 998367.85 resting in front of Bearish POI; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 239254.06 (2-candle hold); POI: H4 BULLISH_FVG [234765.17-236270.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [240144.18-240471.17] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 237956.79; Pure PA: Support-to-Resistance polarity flip @ 240359.72; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict maximum position sizing parameters and mandate M15 inducement sweep confirmation prior to POI limit execution.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3257.89 (3-candle hold); POI: H4 BULLISH_IFVG [3190.27-3226.23] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.53R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: POI: H4 BEARISH_OB [26.67-28.14] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 25.00; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [991533.51-994166.09] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 998367.85 resting in front of Bearish POI; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 239254.06 (2-candle hold); POI: H4 BULLISH_FVG [234765.17-236270.50] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [240144.18-240471.17] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 237956.79; Pure PA: Support-to-Resistance polarity flip @ 240359.72; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9710.09 (4-candle hold); POI: H4 BULLISH_IFVG [9711.58-9721.74] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9732.77-9747.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9732.77; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2618.48; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 2756.85 resting in front of Bearish POI; Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 2626.53
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2226.04; Pure PA: Support-to-Resistance polarity flip @ 2247.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BEARISH_OB [88506.19-88668.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88524.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [117741.72-118597.74] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [119923.31-120856.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 118061.30
- **JD50**: H1_M15_UNALIGNED: Liquidity: BSL swept at 69145.82 (4-candle hold); POI: H1 BULLISH_IFVG [68267.72-68806.66] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 69107.69; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.10R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 41746.62 (2-candle hold); Liquidity: EQH swept at 41865.87 (4-candle hold); M15 MSS: Bearish body close shift below 41767.36; POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41973.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [494.06-504.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [498.96-505.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 489.79; Pure PA: Support-to-Resistance polarity flip @ 501.78
- **BOOM1000**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [16337.91-16353.34] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [16368.38-16409.40] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16361.97; Pure PA: Support-to-Resistance polarity flip @ 16409.40
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 5498.11; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5500.05-5516.30] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5516.13; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

