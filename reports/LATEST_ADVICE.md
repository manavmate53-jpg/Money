# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-03 16:38:45 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 12/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `29` W+L trades (`18W / 11L / 7BE`)
- **Rolling Win Rate**: **62.1%**
- **Profit Factor**: **0.65** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$96.30**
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
- JD75: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [3428.67-3447.21] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 3447.21; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [29.26-29.36] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [29.94-30.66] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 29.69; Pure PA: Support-to-Resistance polarity flip @ 29.61; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: BSL swept at 967726.80 (2-candle hold); POI: H4 BULLISH_OB [958531.84-964622.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [966917.69-970470.94] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 967726.80; Pure PA: Support-to-Resistance polarity flip @ 967180.00; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 232103.85; awaiting 2-candle hold; Liquidity: P4HH swept at 232365.03 (3-candle hold); M15 MSS: Bullish body close shift above 229348.05; POI: H4 BULLISH_IFVG [228210.56-229467.18] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 230385.50; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict H4/H1 trend alignment filters before taking bullish limit pullbacks on Jump Indices to avoid premature counter-trend scaling.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [3428.67-3447.21] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 3447.21; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.23R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [29.26-29.36] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [29.94-30.66] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 29.69; Pure PA: Support-to-Resistance polarity flip @ 29.61; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 967726.80 (2-candle hold); POI: H4 BULLISH_OB [958531.84-964622.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [966917.69-970470.94] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 967726.80; Pure PA: Support-to-Resistance polarity flip @ 967180.00; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 232103.85; awaiting 2-candle hold; Liquidity: P4HH swept at 232365.03 (3-candle hold); M15 MSS: Bullish body close shift above 229348.05; POI: H4 BULLISH_IFVG [228210.56-229467.18] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 230385.50; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 9692.56; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [9687.41-9710.99] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [9703.47-9703.79] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9701.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 3043.96; Inducement Warning: Unswept IDM at 3028.47 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [3015.32-3080.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3050.78; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 30.36 pt SL risks $6.07 (6.1%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 89375.09; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [89251.88-89443.98] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [89553.41-89743.58] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89428.70; Pure PA: Support-to-Resistance polarity flip @ 89531.45; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: SSL swept at 118152.91 (2-candle hold); Liquidity: BSL swept at 118775.22 (3-candle hold); POI: H1 BULLISH_IFVG [118134.66-118350.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 118551.14; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [73472.87-73700.63] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 73440.50; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [40840.20-40843.05] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41044.34-42094.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40842.10; Pure PA: Support-to-Resistance polarity flip @ 41387.47; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [398.20-403.47] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [402.39-418.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 398.20; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: PDH swept at 16040.39 (3-candle hold); POI: H4 BULLISH_IFVG [15957.02-15989.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 5590.89 (3-candle hold); POI: H4 BULLISH_FVG [5577.09-5581.09] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [5590.31-5604.16] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5577.09; Pure PA: Support-to-Resistance polarity flip @ 5583.20; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)

