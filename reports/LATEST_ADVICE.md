# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-13 19:07:31 UTC***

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
- JD75: MACRO_INVALIDATED: Liquidity Watch: PDH wicked at 3183.52; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3072.24-3088.58] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3183.52; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [3198.70-3209.41] reaches/exceeds H4 invalidation 2856.06
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 24.78 (4-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.07; Pure PA: Support-to-Resistance polarity flip @ 25.28; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 988755.34; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1438.45 pt SL risks $7.19 (7.2%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity Watch: PDH wicked at 3183.52; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [3072.24-3088.58] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3183.52; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BEARISH entry zone [3198.70-3209.41] reaches/exceeds H4 invalidation 2856.06
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 24.78 (4-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.07; Pure PA: Support-to-Resistance polarity flip @ 25.28; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 988755.34; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1438.45 pt SL risks $7.19 (7.2%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [9757.17-9798.89] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9799.58
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2837.33 (3-candle hold); POI: H4 BULLISH_IFVG [2692.43-2748.70] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [2811.58-2837.43] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2803.31; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2269.64 (2-candle hold); POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2274.95-2340.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2270.62; Pure PA: Support-to-Resistance polarity flip @ 2269.64; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD10 with 139.56 pt SL (x1.50 Jump gap buffer=209.34 pt) risks $2.09 (2.1%), exceeding $2.00 hard cap.
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 117598.36 (2-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [118921.70-119688.20] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 117353.62; Pure PA: Support-to-Resistance polarity flip @ 117596.14; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: MACRO_INVALIDATED: Liquidity: BSL swept at 63935.54 (2-candle hold); POI: H1 BULLISH_IFVG [63633.59-63874.61] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [63935.54-64580.19] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BEARISH entry zone [64198.09-64317.65] reaches/exceeds H4 invalidation 62721.28
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 43682.53 (5-candle hold); POI: H4 BULLISH_FVG [42728.29-42793.41] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [43023.94-43058.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42759.59; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_FVG [500.11-503.49] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 498.71; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 16095.22 (2-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16095.22; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 5633.78 (4-candle hold); POI: H4 BULLISH_BREAKER [5581.73-5615.19] (NO_IDM_NEEDED); POI: M15 BEARISH_BREAKER [5623.93-5632.06] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5618.76; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

