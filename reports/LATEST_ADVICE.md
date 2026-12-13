# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-13 20:18:22 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 23/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 3182.39; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3072.24-3088.58] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- JD100: MACRO_INVALIDATED: Liquidity Watch: EQL wicked at 25.64; awaiting 3-candle hold; Liquidity: EQH swept at 25.73 (3-candle hold); M15 MSS: Bullish body close shift above 25.23; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.49; Pure PA: Support-to-Resistance polarity flip @ 25.65; MACRO_INVALIDATED: BEARISH entry zone [26.97-27.11] reaches/exceeds H4 invalidation 26.13
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: BSL swept at 988903.86 (3-candle hold); M15 MSS: Bearish body close shift below 989669.17; POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 985303.05; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 252695.34; POI: H4 BULLISH_FVG [247644.35-250038.21] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [253808.28-254889.99] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 251947.98; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.80R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 3182.39; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3072.24-3088.58] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD100**: MACRO_INVALIDATED: Liquidity Watch: EQL wicked at 25.64; awaiting 3-candle hold; Liquidity: EQH swept at 25.73 (3-candle hold); M15 MSS: Bullish body close shift above 25.23; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.49; Pure PA: Support-to-Resistance polarity flip @ 25.65; MACRO_INVALIDATED: BEARISH entry zone [26.97-27.11] reaches/exceeds H4 invalidation 26.13
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 988903.86 (3-candle hold); M15 MSS: Bearish body close shift below 989669.17; POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 985303.05; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 252695.34; POI: H4 BULLISH_FVG [247644.35-250038.21] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [253808.28-254889.99] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 251947.98; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.80R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9814.79 (3-candle hold); POI: H4 BULLISH_OB [9757.17-9798.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9799.58; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2837.33 (3-candle hold); POI: H4 BULLISH_IFVG [2692.43-2748.70] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2811.58-2837.43] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2803.31; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2269.64 (4-candle hold); POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2274.95-2340.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2270.62; Pure PA: Support-to-Resistance polarity flip @ 2288.93; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [87404.40-87485.32] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [87590.13-87650.65] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 87404.40; Pure PA: Support-to-Resistance polarity flip @ 87610.48; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 116996.00; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [117311.86-117600.48] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 117353.62; Pure PA: Support-to-Resistance polarity flip @ 117596.14; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 63935.54; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [62867.59-63906.62] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [63935.54-64580.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 63935.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDH swept at 42930.16 (4-candle hold); POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [43023.94-43058.14] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 42415.01; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [498.71-500.95] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 498.71; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 16095.22 (3-candle hold); POI: M15 BULLISH_IFVG [16093.50-16100.43] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16095.22; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5633.78 (3-candle hold); POI: H4 BULLISH_BREAKER [5581.73-5615.19] (NO_IDM_NEEDED); POI: M15 BEARISH_BREAKER [5623.93-5632.06] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5618.76; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

