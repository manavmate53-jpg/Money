# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 16:13:48 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 11/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `25` W+L trades (`14W / 11L / 7BE`)
- **Rolling Win Rate**: **56.0%**
- **Profit Factor**: **0.40** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.60**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 4059.95 (4-candle hold); M15 MSS: Bearish body close shift below 3994.89; POI: H4 BULLISH_OB [3814.12-3913.36] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [4101.32-4113.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3913.36; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 28.31 (3-candle hold); M15 MSS: Bullish body close shift above 29.16; POI: H1 BULLISH_FVG [29.07-29.23] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [29.56-29.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 29.89; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 963125.10; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [962167.98-962579.30] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 962059.34; Pure PA: Support-to-Resistance polarity flip @ 964147.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1439.45 pt SL risks $7.20 (7.2%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce minimum hold time before break-even activation on Jump Indices to prevent premature stopouts on minor retracements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 4059.95 (4-candle hold); M15 MSS: Bearish body close shift below 3994.89; POI: H4 BULLISH_OB [3814.12-3913.36] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [4101.32-4113.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3913.36; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 28.31 (3-candle hold); M15 MSS: Bullish body close shift above 29.16; POI: H1 BULLISH_FVG [29.07-29.23] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [29.56-29.89] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 29.89; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 963125.10; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 934341.06 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [962167.98-962579.30] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 962059.34; Pure PA: Support-to-Resistance polarity flip @ 964147.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1439.45 pt SL risks $7.20 (7.2%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 9734.33 (4-candle hold); POI: H4 BULLISH_IFVG [9712.27-9737.88] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9732.03-9747.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9734.29; Pure PA: Support-to-Resistance polarity flip @ 9737.88; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3154.29-3155.31] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3228.68-3293.53] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3150.98; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=30.0% < 42% or avg_r=+0.05R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2062.96-2071.64] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2088.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [89331.57-89639.30] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [89926.50-90001.96] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 89844.08
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 117681.26; awaiting 2-candle hold; Liquidity: BSL swept at 118434.94 (2-candle hold); POI: M15 BULLISH_FVG [117639.25-117733.88] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [118399.26-118838.61] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=35.0% < 42% or avg_r=+0.11R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 72082.56; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 72860.19; POI: H1 BULLISH_OB [71883.74-72661.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [72109.59-75214.82] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 72160.42; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 40874.30 (3-candle hold); POI: M15 BULLISH_FVG [41012.88-41076.40] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41387.47; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [378.64-380.42] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 399.82 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 379.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [15957.02-15989.52] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=20.0% < 42% or avg_r=-0.30R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5529.55 (4-candle hold); POI: H1 BULLISH_FVG [5532.61-5533.79] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5538.42-5565.66] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

