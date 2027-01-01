# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2027-01-01 17:18:31 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 41/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `83` W+L trades (`49W / 34L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.70** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.72**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3033.51; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3018.28
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [56.61-56.93] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [57.98-59.37] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 57.44; Pure PA: Support-to-Resistance polarity flip @ 57.79; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 4914.40 pt SL risks $24.57 (24.6%), exceeding $2.00 hard cap.
- 1HZ50V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1709.81 pt SL risks $8.55 (8.5%), exceeding $2.00 hard cap.

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3033.51; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3018.28
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [56.61-56.93] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [57.98-59.37] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 57.44; Pure PA: Support-to-Resistance polarity flip @ 57.79; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 4914.40 pt SL risks $24.57 (24.6%), exceeding $2.00 hard cap.
- **1HZ50V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ50V with 1709.81 pt SL risks $8.55 (8.5%), exceeding $2.00 hard cap.
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 9744.67 (4-candle hold); POI: H4 BEARISH_OB [9744.67-9786.48] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9748.67; Pure PA: Support-to-Resistance polarity flip @ 9744.67; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2631.74 (3-candle hold); POI: H1 BULLISH_OB [2597.79-2640.07] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2645.07-2651.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2645.07; Pure PA: Support-to-Resistance polarity flip @ 2632.92; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2587.95 (4-candle hold); POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2617.79-2640.33] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 2606.64; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 85611.76; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [85680.88-85712.95] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 85661.67; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [116394.27-116582.12] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [118607.73-119918.59] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 116359.93; Pure PA: Support-to-Resistance polarity flip @ 117057.41; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: MACRO_INVALIDATED: Liquidity: P4HH swept at 67510.84 (4-candle hold); POI: H4 BULLISH_IFVG [64906.88-66065.92] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [67510.84-67518.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 67050.40; MACRO_INVALIDATED: BEARISH entry zone [67400.22-67509.90] reaches/exceeds H4 invalidation 64641.58
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 41338.45; awaiting 2-candle hold; POI: M15 BULLISH_OB [41101.36-41335.71] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [41259.46-41916.92] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41471.52; Pure PA: Support-to-Resistance polarity flip @ 41917.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [307.91-309.18] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [316.11-320.39] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 309.57; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 15990.24; awaiting 2-candle hold; POI: H4 BULLISH_OB [15791.88-15916.44] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [15990.24-16023.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 15949.75; Pure PA: Support-to-Resistance polarity flip @ 15973.95
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [5414.82-5453.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5436.02-5448.24] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5423.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

