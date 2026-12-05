# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-05 03:57:27 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3170.19 (4-candle hold); POI: H1 BULLISH_IFVG [3179.74-3217.29] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [3220.84-3293.09] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3205.15; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Liquidity: P4HH swept at 28.64 (3-candle hold); POI: H1 BULLISH_IFVG [27.77-28.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [29.26-29.36] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [968522.00-976499.52] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 972097.97; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 231406.73; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [229778.67-230269.59] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 232812.56 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 231292.45; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require an M15 candle close confirmation past the inducement level and enforce a minimum ATR buffer of 0.75 on all Jump Index stop-loss placements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 3170.19 (4-candle hold); POI: H1 BULLISH_IFVG [3179.74-3217.29] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [3220.84-3293.09] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3205.15; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 28.64 (3-candle hold); POI: H1 BULLISH_IFVG [27.77-28.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [29.26-29.36] (CLEAR_DIRECT_POI); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [958211.43-969476.06] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [968522.00-976499.52] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 972097.97; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 231406.73; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [229778.67-230269.59] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 232812.56 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 231292.45; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 9679.90; awaiting 2-candle hold; POI: H1 BULLISH_OB [9654.47-9674.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9690.90-9690.96] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9679.90; Pure PA: Support-to-Resistance polarity flip @ 9688.77; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 3041.84; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [3036.48-3040.21] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [3122.56-3263.54] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3030.05; Pure PA: Support-to-Resistance polarity flip @ 3053.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [2183.07-2215.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [2236.01-2373.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2235.56; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 90509.87; awaiting 2-candle hold; POI: M15 BULLISH_IFVG [90479.55-90509.87] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [90524.55-90793.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 90339.26; Pure PA: Support-to-Resistance polarity flip @ 90544.06
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_OB [116721.75-117040.20] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117131.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: SSL swept at 73887.05 (4-candle hold); Liquidity Watch: EQH wicked at 74220.10; awaiting 2-candle hold; POI: H4 BULLISH_BREAKER [72109.59-75214.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [74068.87-74300.85] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 73850.43; Pure PA: Support-to-Resistance polarity flip @ 74156.08; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 355.24 pt SL risks $3.55 (3.6%), exceeding $2.00 hard cap.
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [402.39-418.64] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [440.48-441.86] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 436.97; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=20.0% < 52% or avg_r=-0.30R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [15926.81-15992.75] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 16057.18; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=20.0% < 52% or avg_r=-0.30R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 5544.09; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5533.86-5541.16] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5525.10; Pure PA: Support-to-Resistance polarity flip @ 5546.22; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

