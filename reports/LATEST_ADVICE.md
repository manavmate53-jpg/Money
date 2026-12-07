# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 06:33:03 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 16/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `42` W+L trades (`24W / 18L / 7BE`)
- **Rolling Win Rate**: **57.1%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.69**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3348.54 (5-candle hold); POI: H4 BULLISH_IFVG [3295.98-3330.80] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [3321.81-3331.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3282.63; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [26.41-26.67] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [28.26-29.18] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 27.21; Pure PA: Support-to-Resistance polarity flip @ 28.26; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2754.27 pt SL risks $13.77 (13.8%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [239463.25-239664.39] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [241339.71-242311.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 239921.23

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Increase stop loss buffer by 0.5x ATR on all synthetic index limit entries to absorb sudden tick spikes.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3348.54 (5-candle hold); POI: H4 BULLISH_IFVG [3295.98-3330.80] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [3321.81-3331.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3282.63; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [26.41-26.67] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [28.26-29.18] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 27.21; Pure PA: Support-to-Resistance polarity flip @ 28.26; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2754.27 pt SL risks $13.77 (13.8%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [239463.25-239664.39] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [241339.71-242311.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 239921.23
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 11.08 pt SL risks $2.22 (2.2%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 2692.86 (2-candle hold); POI: M15 BULLISH_FVG [2693.85-2698.53] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2779.92-2859.10] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2692.86; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2142.85 (2-candle hold); POI: H4 BULLISH_OB [2071.57-2123.33] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2123.33-2146.14] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2155.55; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 88607.97 (4-candle hold); POI: H1 BULLISH_FVG [88591.13-88617.37] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [88863.50-88924.45] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88677.27; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDH swept at 117344.29 (2-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 116823.55; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDL swept at 68563.56 (2-candle hold); POI: M15 BULLISH_IFVG [68487.35-68608.61] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [70123.99-71356.53] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 69107.69; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [41756.20-43016.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [42459.83-42813.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 41754.24; Pure PA: Support-to-Resistance polarity flip @ 42501.06; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 7.61 pt SL risks $3.81 (3.8%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 16489.68; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [16144.32-16274.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [16414.89-16512.70] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16421.25; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5520.09 (4-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 5523.05; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

