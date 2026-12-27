# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-27 03:23:18 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 36/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2881.92; awaiting 3-candle hold; Liquidity: PDH swept at 2900.58 (4-candle hold); M15 MSS: Bearish body close shift below 2897.17; POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2886.34-2928.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2848.92; Pure PA: Support-to-Resistance polarity flip @ 2928.89; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 40.93; awaiting 3-candle hold; POI: H4 BULLISH_FVG [39.89-40.50] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [40.93-41.11] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 39.72
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 998722.91; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [260668.14-265084.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2881.92; awaiting 3-candle hold; Liquidity: PDH swept at 2900.58 (4-candle hold); M15 MSS: Bearish body close shift below 2897.17; POI: H4 BULLISH_OB [2791.62-2874.87] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2886.34-2928.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2848.92; Pure PA: Support-to-Resistance polarity flip @ 2928.89; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 40.93; awaiting 3-candle hold; POI: H4 BULLISH_FVG [39.89-40.50] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [40.93-41.11] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 39.72
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 998722.91; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [260668.14-265084.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [259880.73-268481.40] (CLEAR_DIRECT_POI)
- **1HZ10V**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 9870.10; POI: M15 BULLISH_IFVG [9862.15-9867.34] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [9896.49-9917.36] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9888.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2792.39; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 2756.53; POI: H4 BULLISH_IFVG [2755.41-2772.66] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2783.31-2842.95] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2765.15; Pure PA: Support-to-Resistance polarity flip @ 2777.91; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2456.92-2474.10] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2526.13-2536.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2512.23; Pure PA: Support-to-Resistance polarity flip @ 2536.85; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: POI: M15 BULLISH_FVG [84720.46-84745.39] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [84869.55-85105.18] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 84908.66; Candlestick Trigger: BULLISH_ENGULFING
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 123032.29; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [121436.03-122479.33] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [122773.00-123076.25] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 122982.53; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 61295.42 (2-candle hold); POI: H4 BULLISH_IFVG [59952.83-60038.84] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [61117.66-61163.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 60679.77; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [39790.82-40699.22] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [40996.29-41496.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 40889.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 362.12 (3-candle hold); POI: H4 BULLISH_IFVG [356.42-360.64] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [378.20-381.93] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 362.11; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 15945.30 (4-candle hold); POI: H1 BULLISH_OB [15901.75-15954.26] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [15948.11-16032.05] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16026.36; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [5438.57-5474.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [5496.63-5519.24] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5488.44

