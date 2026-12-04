# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-04 16:57:12 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 13/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3179.17 (3-candle hold); POI: M15 BULLISH_OB [3170.19-3202.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3223.45-3248.29] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [28.27-28.71] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [29.26-29.36] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 28.89; Pure PA: Support-to-Resistance polarity flip @ 29.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 977885.30 (3-candle hold); POI: H4 BULLISH_FVG [967349.60-974901.14] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [978571.88-980054.78] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 973652.61; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 227909.60 (4-candle hold); POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Pure PA: Support-to-Resistance polarity flip @ 229031.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require an M15 candle close confirmation past the inducement level and enforce a minimum ATR buffer of 0.75 on all Jump Index stop-loss placements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3179.17 (3-candle hold); POI: M15 BULLISH_OB [3170.19-3202.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3223.45-3248.29] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [28.27-28.71] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [29.26-29.36] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 28.89; Pure PA: Support-to-Resistance polarity flip @ 29.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 977885.30 (3-candle hold); POI: H4 BULLISH_FVG [967349.60-974901.14] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [978571.88-980054.78] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 973652.61; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 227909.60 (4-candle hold); POI: H1 BULLISH_OB [226292.45-228574.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [227761.69-232365.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 228979.25; Pure PA: Support-to-Resistance polarity flip @ 229031.94; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9667.57 (4-candle hold); POI: M15 BULLISH_OB [9654.80-9664.66] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9666.14-9688.16] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9667.57; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [3038.39-3104.41] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3122.56-3263.54] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 3102.44; MACRO_INVALIDATED: BEARISH entry zone [3189.81-3196.30] reaches/exceeds H4 invalidation 2962.03
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 2345.78 (2-candle hold); POI: H4 BULLISH_FVG [2314.81-2321.40] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2299.26-2406.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2327.66; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 90805.76 (3-candle hold); POI: H4 BULLISH_BREAKER [89731.64-90039.99] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [90524.55-90793.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 90339.26; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 117242.64; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [116529.27-116696.84] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 118018.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 74106.43 (4-candle hold); Liquidity Watch: PDH wicked at 74391.12; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [72109.59-75214.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [74804.92-75885.32] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 73850.43; Pure PA: Support-to-Resistance polarity flip @ 74300.85; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 42175.87; awaiting 2-candle hold; Liquidity: BSL swept at 42295.55 (4-candle hold); POI: H4 BULLISH_BREAKER [41044.34-42094.22] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42086.52; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [402.39-418.64] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [440.67-452.29] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [15811.08-15902.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [15926.81-15992.75] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15934.48; Pure PA: Support-to-Resistance polarity flip @ 15992.75; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 5484.86; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 5477.57 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [5498.71-5500.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5496.81; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

