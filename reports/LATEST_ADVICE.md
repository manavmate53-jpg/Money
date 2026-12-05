# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-05 01:27:14 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 14/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `33` W+L trades (`20W / 13L / 7BE`)
- **Rolling Win Rate**: **60.6%**
- **Profit Factor**: **0.65** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.88**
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3163.62 (4-candle hold); POI: M15 BULLISH_IFVG [3178.52-3190.80] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [3187.71-3229.00] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3205.15; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [28.68-28.70] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [29.26-29.36] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 28.89; Pure PA: Support-to-Resistance polarity flip @ 29.23; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: SSL swept at 972097.97 (4-candle hold); Liquidity: PDH swept at 973652.61 (3-candle hold); M15 MSS: Bullish body close shift above 970829.23; POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [974684.34-976307.56] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 968739.41; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQH swept at 231406.73 (4-candle hold); POI: M15 BULLISH_IFVG [230594.16-230661.48] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [230546.16-231201.49] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 231292.45; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require an M15 candle close confirmation past the inducement level and enforce a minimum ATR buffer of 0.75 on all Jump Index stop-loss placements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3163.62 (4-candle hold); POI: M15 BULLISH_IFVG [3178.52-3190.80] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [3187.71-3229.00] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3205.15; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [28.68-28.70] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [29.26-29.36] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 28.89; Pure PA: Support-to-Resistance polarity flip @ 29.23; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 972097.97 (4-candle hold); Liquidity: PDH swept at 973652.61 (3-candle hold); M15 MSS: Bullish body close shift above 970829.23; POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [974684.34-976307.56] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 968739.41; Pure PA: Support-to-Resistance polarity flip @ 972097.97; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 231406.73 (4-candle hold); POI: M15 BULLISH_IFVG [230594.16-230661.48] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [230546.16-231201.49] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 231292.45; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9714.52 (3-candle hold); POI: H1 BULLISH_OB [9654.47-9674.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9690.90-9690.96] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9679.90; Pure PA: Support-to-Resistance polarity flip @ 9688.77; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [3052.72-3060.25] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [3122.56-3263.54] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3030.05; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [2183.07-2215.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2224.27; Pure PA: Support-to-Resistance polarity flip @ 2235.56; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 90509.87 (2-candle hold); POI: M15 BULLISH_IFVG [90541.24-90600.38] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [90524.55-90793.08] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=40.0% < 52% or avg_r=+0.40R <= +0.15R)
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [116560.32-116909.79] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 118342.25 resting in front of Bearish POI; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 73887.05; awaiting 2-candle hold; Liquidity: EQH swept at 74220.10 (4-candle hold); POI: H4 BULLISH_BREAKER [72109.59-75214.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [74068.87-74300.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 73850.43; Pure PA: Support-to-Resistance polarity flip @ 74156.08; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [40180.38-40678.10] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [41756.20-43016.63] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 40743.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 430.09; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [402.39-418.64] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [427.30-440.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 428.44; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [15926.81-15992.75] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 16057.185 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 16021.38; Pure PA: Support-to-Resistance polarity flip @ 16028.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5533.86-5541.16] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); MACRO_INVALIDATED: BEARISH entry zone [5559.24-5561.24] reaches/exceeds H4 invalidation 5470.92

