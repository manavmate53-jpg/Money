# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-15 20:07:32 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 25/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3002.55; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2962.94-2969.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2997.19; Pure PA: Support-to-Resistance polarity flip @ 3047.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [24.78-25.40] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 25.40; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3519.14 pt SL risks $17.60 (17.6%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 261551.29; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [261923.61-261978.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 260633.12; Pure PA: Support-to-Resistance polarity flip @ 260716.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3002.55; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2962.94-2969.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2997.19; Pure PA: Support-to-Resistance polarity flip @ 3047.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [24.78-25.40] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 25.40; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 3519.14 pt SL risks $17.60 (17.6%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 261551.29; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [261923.61-261978.21] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 260633.12; Pure PA: Support-to-Resistance polarity flip @ 260716.76; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 9797.52 (4-candle hold); POI: H4 BULLISH_OB [9773.82-9812.33] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9818.40-9834.29] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9800.05; Pure PA: Support-to-Resistance polarity flip @ 9812.31; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2945.02; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_BREAKER [2909.50-2925.53] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2891.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2311.46; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2248.14-2261.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2261.89-2350.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2309.38; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [86648.17-86671.88] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [86781.88-86823.06] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [116621.79-117496.69] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [118320.78-118854.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 118320.78; Pure PA: Support-to-Resistance polarity flip @ 118744.81
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 63774.65 (4-candle hold); M15 MSS: Bullish body close shift above 64465.45; POI: H1 BULLISH_FVG [64652.98-64899.73] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [65120.27-65340.47] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 64925.14; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [42427.35-43547.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [43106.08-43961.33] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43396.64; Pure PA: Support-to-Resistance polarity flip @ 43211.23; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [440.14-448.84] (NO_IDM_NEEDED)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 16055.27 (3-candle hold); POI: H4 BULLISH_OB [16011.21-16085.67] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16085.67-16090.48] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16073.14; Pure PA: Support-to-Resistance polarity flip @ 16119.81; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [5424.80-5454.08] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5437.32-5469.81] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5469.81; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

