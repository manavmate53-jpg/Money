# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-03 18:44:51 UTC***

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
- JD75: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [3572.41-3625.91] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3482.88
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 29.36; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 29.54; POI: H1 BULLISH_IFVG [29.39-29.63] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [29.94-30.66] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 28.89; Pure PA: Support-to-Resistance polarity flip @ 29.61; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: MACRO_INVALIDATED: Liquidity: P4HL swept at 962495.18 (2-candle hold); POI: H4 BULLISH_OB [958531.84-964622.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [966917.69-970470.94] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 962059.34; Pure PA: Support-to-Resistance polarity flip @ 964147.93; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [961221.94-961932.62] reaches/falls below H4 invalidation 961321.87
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 232365.03 (4-candle hold); M15 MSS: Bearish body close shift below 231065.30; POI: H4 BULLISH_IFVG [228210.56-229467.18] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 230385.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict H4/H1 trend alignment filters before taking bullish limit pullbacks on Jump Indices to avoid premature counter-trend scaling.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [3572.41-3625.91] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3482.88
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 29.36; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 29.54; POI: H1 BULLISH_IFVG [29.39-29.63] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [29.94-30.66] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 28.89; Pure PA: Support-to-Resistance polarity flip @ 29.61; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 962495.18 (2-candle hold); POI: H4 BULLISH_OB [958531.84-964622.73] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [966917.69-970470.94] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 962059.34; Pure PA: Support-to-Resistance polarity flip @ 964147.93; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [961221.94-961932.62] reaches/falls below H4 invalidation 961321.87
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 232365.03 (4-candle hold); M15 MSS: Bearish body close shift below 231065.30; POI: H4 BULLISH_IFVG [228210.56-229467.18] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 230385.50; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [9687.41-9710.99] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [9703.47-9703.79] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9701.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2969.84 (4-candle hold); POI: H1 BULLISH_IFVG [2967.74-2969.55] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3015.32-3080.32] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3028.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 28.31 pt SL risks $5.66 (5.7%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [89653.84-89773.26] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [89631.34-89825.16] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89602.66; Pure PA: Support-to-Resistance polarity flip @ 89805.47
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 118597.74 (4-candle hold); POI: H4 BULLISH_IFVG [118399.26-118838.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 118775.22; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 73583.28 (2-candle hold); POI: H1 BULLISH_FVG [72860.13-73039.33] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 73440.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [40840.20-40843.05] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41044.34-42094.22] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 40842.10; Pure PA: Support-to-Resistance polarity flip @ 41387.47; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 410.14; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [398.20-403.47] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [402.39-418.64] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 16018.73; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [15957.02-15989.52] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 16028.48; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 12.71 pt SL risks $2.54 (2.5%), exceeding $2.00 hard cap.

