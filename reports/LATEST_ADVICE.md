# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-29 18:53:15 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [2738.54-2749.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2776.98; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [45.74-46.17] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [46.07-46.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 45.29; Candlestick Trigger: BULLISH_PIN_BAR
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [993202.28-995298.08] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.68R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 268006.28; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 268300.08 resting in front of Bearish POI; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [2738.54-2749.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2776.98; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [45.74-46.17] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [46.07-46.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 45.29; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [993202.28-995298.08] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.68R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 268006.28; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 268300.08 resting in front of Bearish POI; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 9850.91 (3-candle hold); POI: H4 BEARISH_OB [9896.49-9917.36] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9853.04; Pure PA: Support-to-Resistance polarity flip @ 9869.34; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2778.29; awaiting 3-candle hold; POI: H4 BULLISH_FVG [2748.15-2756.98] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2778.27-2794.68] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2736.02; Pure PA: Support-to-Resistance polarity flip @ 2797.93
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_BREAKER [2673.72-2690.36] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2641.22; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 85231.52 (4-candle hold); Liquidity: BSL swept at 85310.34 (3-candle hold); POI: H4 BULLISH_OB [84539.00-84821.06] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [85330.03-85514.17] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 85310.34; Pure PA: Support-to-Resistance polarity flip @ 85231.52; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD25**: H1_M15_UNALIGNED: Liquidity: PDL swept at 120846.11 (2-candle hold); POI: H4 BULLISH_IFVG [119572.62-120927.61] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [120927.61-122086.06] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120846.11; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [59156.31-60806.02] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 62683.96; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on R_75 with 374.22 pt SL risks $3.74 (3.7%), exceeding $2.00 hard cap.
- **R_100**: MACRO_INVALIDATED: Liquidity: P4HL swept at 325.21 (4-candle hold); POI: H1 BULLISH_IFVG [324.52-325.21] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [328.67-335.42] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 331.88; MACRO_INVALIDATED: BULLISH entry zone [325.46-326.24] reaches/falls below H4 invalidation 335.42
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [15997.33-16022.20] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16003.80; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 5449.79 (4-candle hold); POI: M15 BULLISH_IFVG [5424.37-5432.64] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [5438.57-5474.80] (CLEAR_DIRECT_POI); Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

