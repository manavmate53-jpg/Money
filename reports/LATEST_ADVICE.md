# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-30 03:33:18 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 39/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `83` W+L trades (`49W / 34L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.70** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.72**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 2657.00; awaiting 3-candle hold; POI: M15 BULLISH_IFVG [2684.35-2687.21] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2698.53
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [46.53-48.37] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [50.93-50.97] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 983716.98; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [979504.28-983089.21] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [989394.99-990481.71] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 983716.98; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 267592.85; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [267346.97-269018.74] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 2657.00; awaiting 3-candle hold; POI: M15 BULLISH_IFVG [2684.35-2687.21] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2698.53
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [46.53-48.37] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [50.93-50.97] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 983716.98; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [979504.28-983089.21] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [989394.99-990481.71] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 983716.98; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 267592.85; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [267346.97-269018.74] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 9983.61 resting in front of Bearish POI; Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9838.34
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2650.50-2681.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2756.98-2841.62] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2668.84; Pure PA: Support-to-Resistance polarity flip @ 2741.94; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [2574.50-2580.65] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2617.57-2645.60] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2540.06; Pure PA: Support-to-Resistance polarity flip @ 2630.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H1 BEARISH_OB [85514.17-85747.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85400.83; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDL swept at 118889.60 (4-candle hold); POI: H1 BULLISH_OB [118096.13-119093.83] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [119585.17-119621.75] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 58318.56 resting in front of Bullish POI; Pure PA: Resistance-to-Support polarity flip @ 63508.57; Candlestick Trigger: BULLISH_ENGULFING
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 43919.40; awaiting 2-candle hold; POI: H4 BULLISH_OB [42279.73-43759.91] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [44191.27-44813.62] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 43627.62; Pure PA: Support-to-Resistance polarity flip @ 44126.36; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 324.05 (3-candle hold); POI: M15 BULLISH_OB [321.27-323.77] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [340.33-341.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 324.05; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDL swept at 16077.51 (4-candle hold); POI: H1 BULLISH_BREAKER [16043.57-16088.86] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16064.28; Pure PA: Support-to-Resistance polarity flip @ 16148.90; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 5390.01; POI: H1 BULLISH_FVG [5394.88-5399.24] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5414.82-5453.91] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 5410.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

