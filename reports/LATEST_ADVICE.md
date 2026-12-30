# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-30 06:57:59 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2731.05; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2686.78-2699.98] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2687.29; Pure PA: Support-to-Resistance polarity flip @ 2733.14; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 51.50 (4-candle hold); POI: H4 BULLISH_FVG [49.05-50.61] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 984714.67 (3-candle hold); POI: M15 BULLISH_OB [979504.28-983089.21] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [989394.99-990481.71] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 983716.98; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [266603.54-270299.42] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2731.05; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2686.78-2699.98] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2687.29; Pure PA: Support-to-Resistance polarity flip @ 2733.14; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 51.50 (4-candle hold); POI: H4 BULLISH_FVG [49.05-50.61] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 984714.67 (3-candle hold); POI: M15 BULLISH_OB [979504.28-983089.21] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [989394.99-990481.71] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 983716.98; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [266603.54-270299.42] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 9828.19 (4-candle hold); POI: M15 BULLISH_IFVG [9824.06-9832.66] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 9983.61 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 9849.89; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2650.50-2681.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2756.98-2841.62] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2668.84; Pure PA: Support-to-Resistance polarity flip @ 2691.60; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2608.36-2648.56] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2540.06; Pure PA: Support-to-Resistance polarity flip @ 2578.66; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 85611.76; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [85400.83-85421.71] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [85514.17-85747.44] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85515.49; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [118096.13-119093.83] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [119585.17-119621.75] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 64001.73 (2-candle hold); POI: H4 BULLISH_FVG [63339.76-63416.52] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 63508.57; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 42726.14 (2-candle hold); POI: H4 BULLISH_OB [42279.73-43759.91] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42883.56; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 319.38; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [322.92-324.05] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 324.05; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 16128.56; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16064.28-16105.63] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16078.63; Pure PA: Support-to-Resistance polarity flip @ 16148.90; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 5426.70; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [5390.01-5411.15] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5414.82-5453.91] (CLEAR_DIRECT_POI)

