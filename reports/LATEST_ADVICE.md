# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-24 17:07:40 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 33/30)`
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
- JD75: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2792.36-2834.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2857.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 30.70; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 29.37 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [30.61-31.01] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 30.93; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: SSL swept at 1015846.50 (4-candle hold); POI: M15 BULLISH_IFVG [1017078.01-1019208.71] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1020110.44-1021745.20] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Pure PA: Support-to-Resistance polarity flip @ 1018224.02; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: EQL swept at 252438.77 (2-candle hold); POI: H4 BULLISH_IFVG [251475.88-252828.96] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 251399.14; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Maintain strict limit pullback execution thresholds on CRASH1000 while ensuring M15 structural displacement validates entry candles.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2792.36-2834.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2857.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 30.70; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 29.37 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [30.61-31.01] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 30.93; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 1015846.50 (4-candle hold); POI: M15 BULLISH_IFVG [1017078.01-1019208.71] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1020110.44-1021745.20] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Pure PA: Support-to-Resistance polarity flip @ 1018224.02; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: EQL swept at 252438.77 (2-candle hold); POI: H4 BULLISH_IFVG [251475.88-252828.96] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 251399.14; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9974.14 (2-candle hold); POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9974.51-9998.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9975.36; Pure PA: Support-to-Resistance polarity flip @ 9976.50; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 2954.62 resting in front of Bearish POI; Price Action: Strict Bearish One-Time Framing (LL+LH+LC)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2494.20 (2-candle hold); POI: H4 BULLISH_BREAKER [2386.06-2452.98] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2461.48; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 85836.03; POI: H4 BULLISH_IFVG [85331.61-85375.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [85499.17-85789.36] (NO_IDM_NEEDED)
- **JD25**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [119473.20-119949.65] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120549.27-121074.03] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 120049.07; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 54899.59 (4-candle hold); M15 MSS: Bullish body close shift above 55502.04; POI: H1 BULLISH_IFVG [55599.66-55601.03] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [55754.38-56030.16] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 44303.56; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [43684.09-44215.09] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 44019.06; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 332.64; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BEARISH_FVG [335.22-339.38] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 340.44
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [16532.19-16627.10] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16640.45-16774.58] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5432.03 (2-candle hold); POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [5436.22-5437.95] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5432.03; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

