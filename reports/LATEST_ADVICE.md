# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-30 20:07:45 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 10/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `17` W+L trades (`7W / 10L / 7BE`)
- **Rolling Win Rate**: **41.2%**
- **Profit Factor**: **0.31** (Target: $\ge 1.50$)
- **Max Drawdown**: **6.5%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.47**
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3775.07-3802.25] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [3802.25-3883.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3807.09; Pure PA: Support-to-Resistance polarity flip @ 3889.73; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [34.35-34.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [34.92-35.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 34.92; Pure PA: Support-to-Resistance polarity flip @ 34.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: BSL swept at 951914.49 (2-candle hold); Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; POI: M15 BEARISH_FVG [950992.33-951603.69] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 949401.79; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQH swept at 235778.27 (2-candle hold); POI: H4 BULLISH_FVG [233163.66-235200.27] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [236676.43-238190.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 233137.82; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD10.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3775.07-3802.25] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [3802.25-3883.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3807.09; Pure PA: Support-to-Resistance polarity flip @ 3889.73; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [34.35-34.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [34.92-35.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 34.92; Pure PA: Support-to-Resistance polarity flip @ 34.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 951914.49 (2-candle hold); Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; POI: M15 BEARISH_FVG [950992.33-951603.69] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 949401.79; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 235778.27 (2-candle hold); POI: H4 BULLISH_FVG [233163.66-235200.27] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [236676.43-238190.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 233137.82; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [9697.92-9720.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9738.59; Pure PA: Support-to-Resistance polarity flip @ 9758.04; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [3154.29-3155.31] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3165.62
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [1980.07-1997.07] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [1964.01-2018.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1980.07; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [88559.96-88692.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [88704.11-88909.41] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 88809.94; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [119357.94-119944.58] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 122039.15 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 120092.72; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 79430.94 (2-candle hold); POI: H1 BULLISH_IFVG [78798.85-79453.24] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [81176.92-82476.24] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 79996.38; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 42517.65 (4-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_BREAKER [42555.42-42888.20] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42690.30; Pure PA: Support-to-Resistance polarity flip @ 42517.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [364.32-370.64] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 356.86; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 15827.60 (2-candle hold); POI: H4 BULLISH_IFVG [15752.81-15816.75] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [15767.19-15854.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15791.38; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: SSL swept at 5669.34 (3-candle hold); Liquidity: BSL swept at 5691.50 (4-candle hold); POI: H4 BULLISH_IFVG [5654.07-5674.35] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [5677.15-5686.92] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5676.82; MACRO_INVALIDATED: BULLISH entry zone [5672.83-5675.52] reaches/falls below H4 invalidation 5674.86

