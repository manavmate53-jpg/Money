# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-23 17:58:36 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 32/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `79` W+L trades (`46W / 33L / 7BE`)
- **Rolling Win Rate**: **58.2%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$87.02**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2834.80; awaiting 3-candle hold; Liquidity: EQH swept at 2900.70 (3-candle hold); POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2879.85-2921.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2853.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 27.87 resting in front of Bullish POI; POI: H1 BEARISH_BREAKER [28.98-29.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 28.59
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [1019607.27-1019819.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1020169.32
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 249856.78; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247980.25; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce strict HTF alignment filtering by prohibiting bullish limit entries on assets exhibiting a macro daily and H4 downtrend unless an external sell-side liquidity sweep and verified CHoCH are confirmed.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2834.80; awaiting 3-candle hold; Liquidity: EQH swept at 2900.70 (3-candle hold); POI: H4 BULLISH_OB [2746.65-2843.03] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2879.85-2921.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2834.01; Pure PA: Support-to-Resistance polarity flip @ 2853.40; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 27.87 resting in front of Bullish POI; POI: H1 BEARISH_BREAKER [28.98-29.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 28.59
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [1019607.27-1019819.81] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1020169.32
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 249856.78; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247980.25; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 10024.40 (3-candle hold); M15 MSS: Bearish body close shift below 9998.66; POI: H4 BULLISH_OB [9948.88-9970.26] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [10005.91-10022.67] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9974.51; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2814.85; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2826.19-2826.34] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2954.62 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 2863.69; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2315.19 (3-candle hold); POI: H4 BULLISH_IFVG [2257.50-2287.94] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2315.33-2369.43] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 86465.03; awaiting 3-candle hold; POI: H4 BULLISH_BREAKER [86097.93-86413.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [86515.95-86835.68] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 86330.88
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 124396.37; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [120835.43-123090.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 123776.52; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 60042.65 (4-candle hold); POI: H1 BULLISH_IFVG [59585.08-59678.39] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [60062.11-60301.71] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 60003.67; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 42478.00; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [42597.16-43163.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42602.22; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [342.55-345.62] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 343.70; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=-0.03R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 16729.20; awaiting 2-candle hold; POI: H4 BULLISH_FVG [16640.45-16774.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [16774.58-17018.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16717.77
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5486.56-5488.83] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [5545.15-5568.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5523.12; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)

