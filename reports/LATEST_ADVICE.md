# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-14 04:22:41 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3072.24-3088.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3052.99; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.20; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.49; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: PDH swept at 993819.28 (4-candle hold); POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 992143.78; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 261852.39 (2-candle hold); POI: H4 BULLISH_FVG [257064.60-260228.47] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3072.24-3088.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3052.99; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.20; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.49; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 993819.28 (4-candle hold); POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 992143.78; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 261852.39 (2-candle hold); POI: H4 BULLISH_FVG [257064.60-260228.47] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 9798.34; awaiting 2-candle hold; Liquidity: PDH swept at 9814.79 (3-candle hold); POI: H4 BULLISH_OB [9757.17-9798.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9799.58-9800.61] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9799.58; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [2783.96-2794.72] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_FVG [2806.18-2807.48] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2803.31; Candlestick Trigger: BEARISH_ENGULFING
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 2225.39 (2-candle hold); POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2261.89-2350.90] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2261.89; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH SL 2191.92 sits beyond H4 invalidation 2210.51
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 203.34 pt SL (x1.50 Jump gap buffer=305.01 pt) risks $3.05 (3.1%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 116627.17 (5-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [117688.12-118143.54] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117726.09; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [62867.59-63653.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [63413.58-63653.78] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 63226.81; Pure PA: Support-to-Resistance polarity flip @ 63807.70
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDH swept at 42646.44 (3-candle hold); POI: H1 BULLISH_IFVG [41382.24-41774.30] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43023.94-43058.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42415.01; Pure PA: Support-to-Resistance polarity flip @ 42793.41; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 484.64 (4-candle hold); POI: H1 BULLISH_IFVG [488.78-491.90] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [490.48-493.30] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 490.79; Pure PA: Support-to-Resistance polarity flip @ 491.52; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 16087.68; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [16017.26-16059.35] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16120.05; Pure PA: Support-to-Resistance polarity flip @ 16133.67; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: EQH swept at 5587.33 (4-candle hold); POI: H4 BULLISH_IFVG [5564.32-5581.73] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5612.78-5635.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5561.70; Pure PA: Support-to-Resistance polarity flip @ 5591.53; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [5580.87-5584.88] reaches/exceeds H4 invalidation 5538.27

