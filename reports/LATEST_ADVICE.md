# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-07 23:37:34 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 17/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `46` W+L trades (`26W / 20L / 7BE`)
- **Rolling Win Rate**: **56.5%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.1%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$91.96**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 3276.11; awaiting 3-candle hold; Liquidity: PDH swept at 3303.05 (4-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 3276.11; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [24.41-24.95] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 23.77; Candlestick Trigger: BULLISH_PIN_BAR
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1006010.77 (3-candle hold); POI: H4 BULLISH_FVG [991533.51-994166.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1006010.77-1006277.41] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1002609.35; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 242392.19; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [241531.65-241939.50] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_FVG [242522.25-242772.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 242748.46; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce strict maximum position sizing parameters and mandate M15 inducement sweep confirmation prior to POI limit execution.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 3276.11; awaiting 3-candle hold; Liquidity: PDH swept at 3303.05 (4-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [3321.81-3331.99] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 3276.11; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: POI: H4 BEARISH_FVG [24.41-24.95] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 23.77; Candlestick Trigger: BULLISH_PIN_BAR
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1006010.77 (3-candle hold); POI: H4 BULLISH_FVG [991533.51-994166.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [1006010.77-1006277.41] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1002609.35; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 242392.19; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [241531.65-241939.50] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_FVG [242522.25-242772.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 242748.46; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 9742.42 (2-candle hold); POI: H4 BULLISH_IFVG [9711.58-9721.74] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9751.15-9752.04] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9732.77; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [2651.84-2656.48] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2756.85 resting in front of Bearish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 2674.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ100V with 29.05 pt SL risks $5.81 (5.8%), exceeding $2.00 hard cap.
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 88607.97; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [88504.00-88624.40] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 88900.53 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 88669.23; Pure PA: Support-to-Resistance polarity flip @ 88677.27
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [119064.99-120080.23] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [120080.23-120994.06] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_PIN_BAR
- **JD50**: MACRO_INVALIDATED: Liquidity: P4HL swept at 67239.79 (2-candle hold); POI: M15 BULLISH_FVG [67253.13-67271.84] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [67991.97-69879.56] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 67991.97; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [67206.21-67318.76] reaches/falls below H4 invalidation 69879.56
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [40937.41-41015.38] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [41754.24-42126.69] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 41245.71; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 467.15 (3-candle hold); POI: H4 BULLISH_FVG [454.58-467.15] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [502.18-514.55] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 477.93; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 16388.01; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 16374.25; POI: H4 BULLISH_IFVG [16397.74-16409.40] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [16422.99-16494.06] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16421.25; Pure PA: Support-to-Resistance polarity flip @ 16447.89; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5491.54 (5-candle hold); POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5529.59-5590.89] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5532.19; Pure PA: Support-to-Resistance polarity flip @ 5545.91; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

