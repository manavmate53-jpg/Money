# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 13:42:46 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `45` W+L trades (`26W / 19L / 7BE`)
- **Rolling Win Rate**: **57.8%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.59**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3275.02; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3190.27-3226.23] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 26.89; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 26.84; POI: H1 BULLISH_IFVG [25.89-26.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.41-26.67] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 26.14; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 1000302.35; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [991533.51-998351.18] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [1000612.29-1001245.47] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.11R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 240471.17 (2-candle hold); POI: H4 BULLISH_FVG [239463.25-239664.39] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [241939.50-242748.46] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 239921.23; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Disable immediate micro-trailing stops on entries exceeding 2.5R planned target; require price to clear internal M15 inducement before locking profit past 1.0R.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3275.02; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3190.27-3226.23] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 26.89; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 26.84; POI: H1 BULLISH_IFVG [25.89-26.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.41-26.67] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 26.14; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 1000302.35; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [991533.51-998351.18] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [1000612.29-1001245.47] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.11R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 240471.17 (2-candle hold); POI: H4 BULLISH_FVG [239463.25-239664.39] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [241939.50-242748.46] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 239921.23; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ10V**: MACRO_INVALIDATED: Liquidity: EQL swept at 9690.32 (3-candle hold); POI: H4 BULLISH_IFVG [9687.42-9690.96] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9732.77-9747.28] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9710.09; MACRO_INVALIDATED: BULLISH entry zone [9687.74-9690.64] reaches/falls below H4 invalidation 9689.61
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 2670.76; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [2663.36-2670.76] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2718.28-2756.85] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2674.43
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2152.64; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 2226.04 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2154.27; Pure PA: Support-to-Resistance polarity flip @ 2155.55; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BEARISH_FVG [88483.13-88558.73] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88603.87; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 117724.11; POI: H4 BULLISH_IFVG [117741.72-118597.74] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117983.43; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [68267.72-68806.66] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [68829.95-69665.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 69107.69; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 41838.26 (2-candle hold); POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41973.11; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [494.06-504.74] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [508.15-522.35] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [16422.99-16494.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16361.97
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 5516.13; awaiting 2-candle hold; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5521.13; Candlestick Trigger: BULLISH_PIN_BAR

