# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 23:07:56 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 14/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `33` W+L trades (`20W / 13L / 7BE`)
- **Rolling Win Rate**: **60.6%**
- **Profit Factor**: **0.65** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.88**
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [3212.62-3248.29] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3295.98-3330.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3222.07; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 27.41 (5-candle hold); POI: H1 BULLISH_FVG [27.96-28.17] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [29.26-29.36] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.27; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 970116.79; awaiting 2-candle hold; POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [970483.00-972366.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 968739.41; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 231292.45; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 230984.84; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require an M15 candle close confirmation past the inducement level and enforce a minimum ATR buffer of 0.75 on all Jump Index stop-loss placements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [3212.62-3248.29] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3295.98-3330.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3222.07; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 27.41 (5-candle hold); POI: H1 BULLISH_FVG [27.96-28.17] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [29.26-29.36] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.27; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 970116.79; awaiting 2-candle hold; POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [970483.00-972366.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 968739.41; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 231292.45; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 230984.84; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 9721.60 (2-candle hold); POI: H4 BULLISH_OB [9654.80-9690.90] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [9714.71-9736.52] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9703.26; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 3053.41; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [3038.12-3090.33] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3122.56-3263.54] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3030.05; Pure PA: Support-to-Resistance polarity flip @ 3050.78; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 1898.4 resting in front of Bullish POI; POI: H4 BEARISH_OB [2236.01-2373.90] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2224.27; Pure PA: Support-to-Resistance polarity flip @ 2304.45
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 90672.94 (3-candle hold); POI: H1 BULLISH_FVG [90460.98-90467.11] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [90524.55-90793.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 90339.26; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 116696.84 (3-candle hold); POI: M15 BULLISH_IFVG [116560.32-116909.79] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 118342.25 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 117131.56; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 74391.12 (2-candle hold); POI: H4 BULLISH_BREAKER [72109.59-75214.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 73850.43; Pure PA: Support-to-Resistance polarity flip @ 74126.86; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [40842.10-41605.93] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 40842.10; Pure PA: Support-to-Resistance polarity flip @ 41279.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [402.39-418.64] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [440.48-441.86] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 428.44; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.40R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 15966.81 (3-candle hold); POI: H4 BULLISH_IFVG [15926.81-15992.75] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [15959.08-16021.38] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15955.68; Pure PA: Support-to-Resistance polarity flip @ 16028.48; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=35.0% < 52% or avg_r=+0.11R <= +0.15R)
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: EQL swept at 5529.57 (4-candle hold); Liquidity: BSL swept at 5533.86 (2-candle hold); POI: H4 BULLISH_FVG [5500.05-5516.30] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5525.10; Pure PA: Support-to-Resistance polarity flip @ 5529.59; MACRO_INVALIDATED: BEARISH entry zone [5559.21-5561.27] reaches/exceeds H4 invalidation 5470.92

