# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-30 16:48:22 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 39/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2872.84 (3-candle hold); M15 MSS: Bullish body close shift above 2814.66; POI: H4 BULLISH_FVG [2758.27-2765.85] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2886.34-2928.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2826.70; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [55.16-55.86] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [56.24-56.97] (CLEAR_DIRECT_POI)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [978345.75-980893.88] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [985176.42-988933.15] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 983716.98; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 272513.13; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [271917.35-272005.50] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 270299.42; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2872.84 (3-candle hold); M15 MSS: Bullish body close shift above 2814.66; POI: H4 BULLISH_FVG [2758.27-2765.85] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2886.34-2928.89] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2826.70; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [55.16-55.86] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [56.24-56.97] (CLEAR_DIRECT_POI)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [978345.75-980893.88] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [985176.42-988933.15] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 983716.98; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 272513.13; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [271917.35-272005.50] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 270299.42; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9772.83 (2-candle hold); M15 MSS: Bullish body close shift above 9795.62; POI: M15 BULLISH_BREAKER [9786.89-9795.62] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9816.83-9848.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9808.76; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2703.13 (3-candle hold); POI: H4 BULLISH_IFVG [2689.98-2695.19] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2756.98-2841.62] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2689.98; Pure PA: Support-to-Resistance polarity flip @ 2695.19; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [2566.85-2585.45] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2561.67; Pure PA: Support-to-Resistance polarity flip @ 2560.69
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 85601.08; awaiting 3-candle hold; Inducement Warning: Unswept IDM at 85156.51 resting in front of Bullish POI; POI: H1 BEARISH_OB [85719.07-85865.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85400.83
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDL swept at 117975.27 (4-candle hold); POI: H4 BEARISH_BREAKER [118529.42-119571.44] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 118607.73; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [62828.06-64056.81] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [41856.20-43192.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI)
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [309.18-313.93] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [316.11-320.39] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 315.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 16186.35; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16128.91-16148.90] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16153.48-16158.86] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16128.56; Pure PA: Support-to-Resistance polarity flip @ 16148.90; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 5463.05 (3-candle hold); POI: H4 BULLISH_IFVG [5455.86-5465.74] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5465.74-5497.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5458.00; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

