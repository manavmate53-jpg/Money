# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 21:57:39 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [3212.62-3248.29] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3295.98-3330.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3222.07; Pure PA: Support-to-Resistance polarity flip @ 3291.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [27.46-27.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [27.96-29.17] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.27; MACRO_INVALIDATED: BULLISH entry zone [27.57-27.68] reaches/falls below H4 invalidation 29.23
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: PDH swept at 973652.61 (4-candle hold); POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [970483.00-972366.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 968739.41; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: BSL swept at 230625.47 (2-candle hold); POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require an M15 candle close confirmation past the inducement level and enforce a minimum ATR buffer of 0.75 on all Jump Index stop-loss placements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [3212.62-3248.29] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [3295.98-3330.80] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3222.07; Pure PA: Support-to-Resistance polarity flip @ 3291.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [27.46-27.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [27.96-29.17] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 28.27; MACRO_INVALIDATED: BULLISH entry zone [27.57-27.68] reaches/falls below H4 invalidation 29.23
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 973652.61 (4-candle hold); POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [970483.00-972366.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 968739.41; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 230625.47 (2-candle hold); POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 9701.37 (4-candle hold); Liquidity Watch: BSL wicked at 9714.52; awaiting 2-candle hold; POI: H4 BULLISH_OB [9654.80-9690.90] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [9714.71-9736.52] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 9713.19; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 3068.85 (4-candle hold); POI: H4 BULLISH_FVG [3038.39-3053.41] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3122.56-3263.54] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3030.05; Pure PA: Support-to-Resistance polarity flip @ 3050.78; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.40R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 1898.4 resting in front of Bullish POI; POI: H4 BEARISH_OB [2299.26-2406.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2280.67; Pure PA: Support-to-Resistance polarity flip @ 2309.52
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 90672.94; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 88897.35 resting in front of Bullish POI; POI: H1 BEARISH_OB [90524.55-90793.08] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 117087.05; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 117315.10; POI: H4 BULLISH_FVG [116529.27-116696.84] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 118342.25 resting in front of Bearish POI; Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 117131.56
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 74300.85 (4-candle hold); Liquidity Watch: P4HH wicked at 75139.82; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [72109.59-75214.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 74219.65; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=50.0% < 52% or avg_r=+0.75R <= +0.15R)
- **R_75**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 42406.84 (5-candle hold); POI: H4 BULLISH_IFVG [40842.10-41605.93] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 40842.10; Pure PA: Support-to-Resistance polarity flip @ 41279.63; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [41229.60-41317.77] reaches/exceeds H4 invalidation 40770.44
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [402.39-418.64] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [440.48-441.86] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 421.10; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 15941.89 (3-candle hold); POI: H4 BULLISH_FVG [15811.08-15902.74] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [15923.35-15928.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 15887.54; Pure PA: Support-to-Resistance polarity flip @ 15969.09; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 5528.74 (2-candle hold); Liquidity: BSL swept at 5533.86 (4-candle hold); POI: H4 BULLISH_FVG [5500.05-5516.30] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5525.10; Pure PA: Support-to-Resistance polarity flip @ 5529.59; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=25.0% < 52% or avg_r=-0.24R <= +0.15R)

