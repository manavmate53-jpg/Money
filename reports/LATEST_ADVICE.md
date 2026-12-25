# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-25 03:57:35 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2880.77; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2792.36-2834.80] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [2864.10-2971.12] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2861.28; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [29.47-30.58] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [31.95-32.48] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 31.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQH swept at 1021627.96 (2-candle hold); POI: H1 BULLISH_IFVG [1017971.07-1018039.83] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [1020110.44-1021745.20] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: PDH swept at 252136.45 (3-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 250102.97; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Maintain strict limit pullback execution thresholds on CRASH1000 while ensuring M15 structural displacement validates entry candles.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 2880.77; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2792.36-2834.80] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [2864.10-2971.12] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2861.28; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [29.47-30.58] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [31.95-32.48] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 31.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 1021627.96 (2-candle hold); POI: H1 BULLISH_IFVG [1017971.07-1018039.83] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [1020110.44-1021745.20] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 252136.45 (3-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 250102.97; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9938.08 (4-candle hold); POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9959.04; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: MACRO_INVALIDATED: Liquidity: BSL swept at 2792.20 (3-candle hold); POI: H4 BULLISH_FVG [2746.54-2772.66] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2746.54; Pure PA: Support-to-Resistance polarity flip @ 2809.57; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; MACRO_INVALIDATED: BEARISH entry zone [2792.83-2804.17] reaches/exceeds H4 invalidation 2667.20
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 2401.77 (4-candle hold); POI: H4 BULLISH_IFVG [2413.63-2422.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2449.92-2459.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2401.50; Pure PA: Support-to-Resistance polarity flip @ 2414.65; MACRO_INVALIDATED: BULLISH SL 2386.19 sits beyond H4 invalidation 2401.77
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 85309.10; awaiting 3-candle hold; Liquidity Watch: EQH wicked at 85336.88; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [85331.61-85375.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [85767.15-85789.36] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 85303.99; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: BSL swept at 120699.74 (3-candle hold); POI: H1 BULLISH_IFVG [120283.15-120294.38] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [120549.27-121074.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120544.33; Pure PA: Support-to-Resistance polarity flip @ 120940.63; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.13R <= +0.15R)
- **JD50**: MACRO_INVALIDATED: Liquidity: BSL swept at 60185.95 (2-candle hold); POI: H4 BULLISH_BREAKER [58408.15-59377.17] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [59106.27-60003.67] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 59377.17; MACRO_INVALIDATED: BEARISH SL 60223.43 sits beyond H4 invalidation 60185.95
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43082.91-43171.82] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 43324.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 335.52; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 337.08; POI: M15 BULLISH_FVG [333.87-334.37] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_BREAKER [335.61-338.10] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 340.44; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: EQL swept at 16555.47 (4-candle hold); POI: H4 BEARISH_IFVG [16640.45-16774.58] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16607.33; MACRO_INVALIDATED: BULLISH entry zone [16550.51-16558.86] reaches/falls below H4 invalidation 16770.21
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [5463.44-5481.55] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5442.89; Pure PA: Support-to-Resistance polarity flip @ 5461.46; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

