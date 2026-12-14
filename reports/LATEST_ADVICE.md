# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-14 04:48:21 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3130.41-3132.84] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 25.20 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.49; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 995267.58; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [993857.77-994866.22] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 998105.94 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 992143.78; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 261852.39 (4-candle hold); POI: H4 BULLISH_FVG [257064.60-260228.47] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3130.41-3132.84] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 25.20 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.49; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 995267.58; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [993857.77-994866.22] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 998105.94 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 992143.78; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 261852.39 (4-candle hold); POI: H4 BULLISH_FVG [257064.60-260228.47] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9798.34 (2-candle hold); Liquidity: EQH swept at 9809.07 (4-candle hold); POI: H4 BULLISH_OB [9757.17-9798.89] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [9804.42-9811.54] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9799.58; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 2790.15; POI: M15 BULLISH_OB [2772.97-2783.96] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_IFVG [2784.19-2791.61] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2261.89-2350.90] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2261.89; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 87274.03; awaiting 3-candle hold; POI: H4 BEARISH_IFVG [87404.40-87439.27] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 87404.40; Pure PA: Support-to-Resistance polarity flip @ 87439.27
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 116627.17 (5-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [117688.12-118143.54] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117726.09; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 63032.96 (2-candle hold); POI: H4 BULLISH_FVG [62867.59-63653.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [63413.58-63653.78] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 63226.81; Pure PA: Support-to-Resistance polarity flip @ 63807.70; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [42223.92-42665.04] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43023.94-43058.14] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 42759.59; Pure PA: Support-to-Resistance polarity flip @ 42793.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 484.64 (4-candle hold); POI: H1 BULLISH_IFVG [488.78-491.90] (NO_IDM_NEEDED); POI: H1 BEARISH_FVG [496.82-498.10] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 490.79; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 16087.68 (3-candle hold); POI: H1 BULLISH_OB [16017.26-16059.35] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16120.05; Pure PA: Support-to-Resistance polarity flip @ 16095.22; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.35R <= +0.15R)
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 5638.97 (4-candle hold); POI: H4 BULLISH_IFVG [5519.21-5524.51] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5612.78-5635.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5561.70; MACRO_INVALIDATED: BEARISH entry zone [5569.68-5573.19] reaches/exceeds H4 invalidation 5538.27

