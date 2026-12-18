# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-18 08:12:58 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 27/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `72` W+L trades (`42W / 30L / 7BE`)
- **Rolling Win Rate**: **58.3%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **12.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$88.23**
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2860.26; POI: H4 BEARISH_FVG [2795.99-2815.31] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2815.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 25.83; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [25.02-25.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.50; Pure PA: Support-to-Resistance polarity flip @ 25.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQL swept at 1016410.13 (2-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1016854.00; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [245060.55-246206.34] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247324.87; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Enforce mandatory wider ATR stop-loss cushioning on 1HZ75V synthetic index trades to prevent normal structural noise and rapid wick retests from prematurely triggering stop-losses.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2860.26; POI: H4 BEARISH_FVG [2795.99-2815.31] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2815.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 25.83; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [25.02-25.50] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.32-26.90] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.50; Pure PA: Support-to-Resistance polarity flip @ 25.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 1016410.13 (2-candle hold); POI: H4 BULLISH_FVG [1006136.69-1011756.76] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [1021737.22-1035057.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 1016854.00; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [245060.55-246206.34] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [247644.35-250038.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 247324.87; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 9874.54; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [9833.52-9848.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9883.65-9889.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9865.58; Pure PA: Support-to-Resistance polarity flip @ 9869.84; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 3086.85; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [2994.89-3026.70] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [3068.00-3097.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 3061.22; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 2312.92; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [2261.89-2350.90] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2386.06-2452.98] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2361.88; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_OB [86097.93-86413.25] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [121733.22-122952.89] (NO_IDM_NEEDED)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_FVG [58070.19-58836.99] (NO_IDM_NEEDED)
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 41375.2729 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [43048.93-43216.43] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42087.39
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 410.47 (2-candle hold); POI: H1 BULLISH_IFVG [407.80-411.37] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [426.92-431.67] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 420.85; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 16221.13 (3-candle hold); POI: M15 BULLISH_OB [16183.37-16198.03] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [16205.01-16261.98] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16178.95; Pure PA: Support-to-Resistance polarity flip @ 16198.54; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 18.29 pt SL risks $3.66 (3.7%), exceeding $2.00 hard cap.

