# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 22:27:22 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 12/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `26` W+L trades (`15W / 11L / 7BE`)
- **Rolling Win Rate**: **57.7%**
- **Profit Factor**: **0.44** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$94.08**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 3776.75; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [3709.44-3798.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [3877.27-4059.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3798.45; Pure PA: Support-to-Resistance polarity flip @ 3789.79; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: MACRO_INVALIDATED: Liquidity: PDL swept at 29.89 (4-candle hold); POI: H4 BULLISH_IFVG [29.56-29.89] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [32.42-33.52] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 30.42; MACRO_INVALIDATED: BULLISH entry zone [30.11-30.21] reaches/falls below H4 invalidation 30.66
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 5129.93 pt SL risks $25.65 (25.6%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 223019.15 (4-candle hold); POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [228788.38-228943.23] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 226264.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Refine trailing protection activation threshold to allow higher R expansion on strong HTF trend days before locking profit.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 3776.75; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [3709.44-3798.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [3877.27-4059.95] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3798.45; Pure PA: Support-to-Resistance polarity flip @ 3789.79; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: MACRO_INVALIDATED: Liquidity: PDL swept at 29.89 (4-candle hold); POI: H4 BULLISH_IFVG [29.56-29.89] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [32.42-33.52] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 30.42; MACRO_INVALIDATED: BULLISH entry zone [30.11-30.21] reaches/falls below H4 invalidation 30.66
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 5129.93 pt SL risks $25.65 (25.6%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 223019.15 (4-candle hold); POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [228788.38-228943.23] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 226264.65; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9721.34 (4-candle hold); POI: H4 BULLISH_IFVG [9712.27-9737.88] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9732.03-9747.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9711.87; Pure PA: Support-to-Resistance polarity flip @ 9720.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 3079.46 (3-candle hold); POI: H4 BULLISH_IFVG [3082.90-3093.53] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [3122.56-3263.54] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3092.79; Pure PA: Support-to-Resistance polarity flip @ 3096.06; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2062.96-2071.64] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 89410.93 (3-candle hold); POI: H4 BULLISH_BREAKER [89331.57-89639.30] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [89553.41-89743.58] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 89395.73; Pure PA: Support-to-Resistance polarity flip @ 89630.57; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDL swept at 119015.61 (4-candle hold); POI: H4 BULLISH_IFVG [118399.26-118838.61] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [119564.36-122852.72] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 119516.58; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 72369.80; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 72340.36; POI: H1 BULLISH_FVG [72103.02-72219.54] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [72109.59-75214.82] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 72369.80; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: MACRO_INVALIDATED: Liquidity Watch: SSL wicked at 41918.96; awaiting 2-candle hold; Liquidity: P4HH swept at 42094.22 (2-candle hold); POI: H4 BULLISH_IFVG [41246.87-41459.43] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41947.68; Pure PA: Support-to-Resistance polarity flip @ 42443.78; MACRO_INVALIDATED: BEARISH entry zone [42142.09-42230.78] reaches/exceeds H4 invalidation 40554.31
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 388.81 (2-candle hold); M15 MSS: Bullish body close shift above 383.59; POI: H4 BULLISH_IFVG [364.32-370.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [387.92-391.01] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 388.81; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: BSL swept at 16040.39 (4-candle hold); M15 MSS: Bearish body close shift below 16048.96; POI: H4 BULLISH_IFVG [15957.02-15989.52] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [5532.61-5557.91] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5550.53-5565.66] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5550.53

