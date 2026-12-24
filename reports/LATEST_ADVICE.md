# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-24 19:52:24 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 34/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `81` W+L trades (`48W / 33L / 7BE`)
- **Rolling Win Rate**: **59.3%**
- **Profit Factor**: **0.72** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.55**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2818.70; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 2827.11; POI: H4 BULLISH_IFVG [2792.36-2834.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2857.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 31.48; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [30.58-30.93] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 31.58; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1013292.61 (3-candle hold); POI: M15 BULLISH_IFVG [1014753.07-1015501.84] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 1015846.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: PDH swept at 251686.29 (3-candle hold); M15 MSS: Bearish body close shift below 250416.91; POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 250102.97; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Maintain strict limit pullback execution thresholds on CRASH1000 while ensuring M15 structural displacement validates entry candles.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2818.70; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 2827.11; POI: H4 BULLISH_IFVG [2792.36-2834.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2857.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 31.48; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [30.58-30.93] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 31.58; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 1013292.61 (3-candle hold); POI: M15 BULLISH_IFVG [1014753.07-1015501.84] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 1015846.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 251686.29 (3-candle hold); M15 MSS: Bearish body close shift below 250416.91; POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 250102.97; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9977.24 (5-candle hold); POI: H4 BULLISH_IFVG [9968.67-9976.50] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [9974.51-9998.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9975.36; Pure PA: Support-to-Resistance polarity flip @ 9976.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2696.55 (4-candle hold); POI: H1 BULLISH_IFVG [2709.00-2721.87] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2759.22-2786.60] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2748.99; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 31.38 pt SL risks $6.28 (6.3%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 85688.55; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [85331.61-85375.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [85767.15-85789.36] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 85836.03
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 120544.33 (4-candle hold); POI: M15 BULLISH_IFVG [119772.79-120176.79] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120549.27-121074.03] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 120049.07; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=20.0% < 55% or avg_r=-0.30R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 54899.59 (4-candle hold); M15 MSS: Bullish body close shift above 55502.04; POI: H4 BULLISH_IFVG [55797.39-56029.49] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [58408.15-59377.17] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 57312.88; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 44420.31 (2-candle hold); POI: H4 BULLISH_FVG [43684.09-44008.33] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [44463.13-44623.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 44019.06; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 334.64 (3-candle hold); POI: H1 BULLISH_IFVG [336.52-339.38] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [339.50-341.56] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 340.44; Pure PA: Support-to-Resistance polarity flip @ 340.44; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 16052.411 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [16640.45-16774.58] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16556.83; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5425.75 (5-candle hold); POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5472.79-5501.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5461.46; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

