# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-13 22:57:55 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 3072.24; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2941.07-3061.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3069.54-3132.84] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 3030.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: MACRO_INVALIDATED: Liquidity: BSL swept at 26.13 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.65; MACRO_INVALIDATED: BEARISH SL 26.32 sits beyond H4 invalidation 26.13
- 1HZ25V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 988755.34
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 255118.57; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 3072.24; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2941.07-3061.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [3069.54-3132.84] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 3030.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: MACRO_INVALIDATED: Liquidity: BSL swept at 26.13 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.65; MACRO_INVALIDATED: BEARISH SL 26.32 sits beyond H4 invalidation 26.13
- **1HZ25V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 988755.34
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 255118.57; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9814.79 (2-candle hold); M15 MSS: Bearish body close shift below 9808.89; POI: H4 BULLISH_OB [9757.17-9798.89] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [9808.89-9829.17] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9799.58; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2786.92 (4-candle hold); POI: H4 BULLISH_IFVG [2692.43-2748.70] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [2811.58-2837.43] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2803.31; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.21R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [2236.01-2373.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2282.63; Pure PA: Support-to-Resistance polarity flip @ 2338.28; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: RISK_CAP_EXCEEDED: Risk $1.71 exceeds live advisor $1.50 (1.5%) ceiling
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [117311.86-117600.48] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 117353.62; Pure PA: Support-to-Resistance polarity flip @ 117596.14; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [61600.21-62867.59] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [64718.04-65065.16] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 63935.54; Pure PA: Support-to-Resistance polarity flip @ 64835.48; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [40383.24-40953.69] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [43023.94-43058.14] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 41357.07; Pure PA: Support-to-Resistance polarity flip @ 41964.23
- **R_100**: H1_M15_UNALIGNED: Liquidity: EQH swept at 496.08 (3-candle hold); M15 MSS: Bearish body close shift below 498.93; POI: H1 BULLISH_BREAKER [488.20-497.66] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [498.72-499.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 490.79; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [16081.11-16092.30] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16095.22; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 5633.78; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [5581.73-5615.19] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [5625.02-5625.50] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5618.76; Candlestick Trigger: BEARISH_PIN_BAR

