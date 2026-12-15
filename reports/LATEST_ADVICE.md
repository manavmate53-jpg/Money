# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-15 06:18:12 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 24/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `66` W+L trades (`40W / 26L / 7BE`)
- **Rolling Win Rate**: **60.6%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.48**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2930.49 (4-candle hold); POI: M15 BULLISH_FVG [2933.78-2937.59] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2935.82; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: MACRO_INVALIDATED: Liquidity Watch: EQL wicked at 25.64; awaiting 3-candle hold; Liquidity: BSL swept at 25.75 (4-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.49; MACRO_INVALIDATED: BEARISH entry zone [25.72-25.85] reaches/exceeds H4 invalidation 24.77
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1018973.10 (4-candle hold); POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [1014838.12-1016621.13] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 264261.13 (2-candle hold); POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [264261.13-265054.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 262747.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2930.49 (4-candle hold); POI: M15 BULLISH_FVG [2933.78-2937.59] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2935.82; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: MACRO_INVALIDATED: Liquidity Watch: EQL wicked at 25.64; awaiting 3-candle hold; Liquidity: BSL swept at 25.75 (4-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.49; MACRO_INVALIDATED: BEARISH entry zone [25.72-25.85] reaches/exceeds H4 invalidation 24.77
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1018973.10 (4-candle hold); POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [1014838.12-1016621.13] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 264261.13 (2-candle hold); POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [264261.13-265054.55] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 262747.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9830.39 (2-candle hold); POI: H4 BULLISH_OB [9773.82-9812.33] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9831.93-9837.82] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 9824.18; Pure PA: Support-to-Resistance polarity flip @ 9834.29; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2872.39; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [2779.92-2859.10] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2840.54-2875.66] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2832.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2214.28; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2104.06-2192.08] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2261.89-2350.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2209.98; Pure PA: Support-to-Resistance polarity flip @ 2211.60; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: POI: H1 BEARISH_OB [87213.25-87351.78] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 87176.16
- **JD25**: H1_M15_UNALIGNED: POI: M15 BULLISH_OB [115909.75-116140.51] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 121287.1 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 116619.30; Candlestick Trigger: BULLISH_PIN_BAR
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 64573.31 (4-candle hold); POI: H4 BULLISH_OB [62294.19-63413.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [64258.44-64328.45] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 64135.79; Pure PA: Support-to-Resistance polarity flip @ 64697.22; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [42427.35-43547.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [43106.08-43961.33] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 42966.39; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 480.35 (5-candle hold); POI: H1 BULLISH_FVG [461.71-472.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [468.57-483.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 470.49; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: EQH swept at 16158.51 (2-candle hold); POI: H4 BULLISH_FVG [16085.67-16090.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16158.37-16196.02] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16120.44; Pure PA: Support-to-Resistance polarity flip @ 16180.28; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; MACRO_INVALIDATED: BEARISH entry zone [16159.54-16167.99] reaches/exceeds H4 invalidation 15985.67
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: P4HH swept at 5477.32 (3-candle hold); POI: H4 BULLISH_IFVG [5429.71-5453.95] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5501.32-5501.38] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BEARISH entry zone [5479.11-5481.33] reaches/exceeds H4 invalidation 5391.97

