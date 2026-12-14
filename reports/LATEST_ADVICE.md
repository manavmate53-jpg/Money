# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-14 02:32:58 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3072.24-3088.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3052.99; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.42; awaiting 3-candle hold; Liquidity: EQH swept at 25.73 (4-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.65; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: PDH swept at 993819.28 (2-candle hold); POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 992143.78; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1698.63 pt SL risks $8.49 (8.5%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3072.24-3088.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3052.99; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.42; awaiting 3-candle hold; Liquidity: EQH swept at 25.73 (4-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.65; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 993819.28 (2-candle hold); POI: H4 BULLISH_FVG [979865.23-986804.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [991533.51-994166.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 992143.78; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1698.63 pt SL risks $8.49 (8.5%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 9814.79 (4-candle hold); POI: H4 BULLISH_OB [9757.17-9798.89] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9813.91-9822.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9799.58; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 2785.45 (4-candle hold); POI: H4 BULLISH_IFVG [2692.43-2748.70] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 2917.98 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2803.31; MACRO_INVALIDATED: BULLISH entry zone [2783.86-2791.94] reaches/falls below H4 invalidation 2785.45
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 2320.77 (2-candle hold); POI: H4 BULLISH_IFVG [2184.89-2247.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2274.95-2340.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2269.64; MACRO_INVALIDATED: BEARISH entry zone [2271.91-2278.42] reaches/exceeds H4 invalidation 2261.89
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [87301.20-87366.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [87404.40-87439.27] (NO_IDM_NEEDED); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [117311.86-117600.48] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 117598.36; Pure PA: Support-to-Resistance polarity flip @ 117596.14; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 63653.78 (3-candle hold); Liquidity: BSL swept at 63935.54 (4-candle hold); POI: H4 BULLISH_FVG [62867.59-63653.78] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [63935.54-64580.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 63226.81; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 648.90 pt SL risks $6.49 (6.5%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 467.03 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [490.48-493.30] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 486.37; Pure PA: Support-to-Resistance polarity flip @ 490.85; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on BOOM1000 with 26.18 pt SL risks $5.24 (5.2%), exceeding $2.00 hard cap.
- **CRASH1000**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (1 H1 bars): Single-candle range spike 4.05x > 3.0x ATR_14

