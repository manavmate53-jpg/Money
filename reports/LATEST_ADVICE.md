# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-14 01:42:28 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3072.24-3088.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3030.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: EQL swept at 25.64 (4-candle hold); Liquidity: EQH swept at 25.73 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.65; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 987012.29 (2-candle hold); POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 985303.05; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1602.01 pt SL risks $8.01 (8.0%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3072.24-3088.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3030.55; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: EQL swept at 25.64 (4-candle hold); Liquidity: EQH swept at 25.73 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.65; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 987012.29 (2-candle hold); POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 985303.05; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1602.01 pt SL risks $8.01 (8.0%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9800.61 (3-candle hold); POI: H4 BULLISH_OB [9757.17-9798.89] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [9822.19-9829.58] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9799.58; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2692.43-2748.70] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [2797.58-2804.78] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2321.16 (3-candle hold); POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2314.30; Pure PA: Support-to-Resistance polarity flip @ 2338.28; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 87439.27; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [87404.40-87610.48] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [87686.34-87897.32] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 87404.40; Pure PA: Support-to-Resistance polarity flip @ 87610.48; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 116877.03 (4-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [117311.86-117600.48] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 117353.62; Pure PA: Support-to-Resistance polarity flip @ 117596.14; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 63653.78 (4-candle hold); Liquidity: BSL swept at 63935.54 (4-candle hold); POI: H4 BULLISH_FVG [62867.59-63653.78] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [63935.54-64580.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 63226.81; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 41772.83; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [41382.24-41774.30] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [42110.16-42665.04] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 41357.07; Pure PA: Support-to-Resistance polarity flip @ 41610.98; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 484.64 (3-candle hold); POI: H1 BULLISH_FVG [482.57-483.45] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [490.48-493.30] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 486.37; Pure PA: Support-to-Resistance polarity flip @ 490.85; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 24.64 pt SL risks $4.93 (4.9%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 5635.60 (3-candle hold); POI: H4 BULLISH_BREAKER [5581.73-5615.19] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [5622.81-5631.54] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5618.76; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

