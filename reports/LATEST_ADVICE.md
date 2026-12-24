# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-24 11:52:10 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 33/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `80` W+L trades (`47W / 33L / 7BE`)
- **Rolling Win Rate**: **58.8%**
- **Profit Factor**: **0.58** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$87.30**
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2898.77 (3-candle hold); POI: H4 BULLISH_IFVG [2792.36-2834.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2860.87; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity: P4HL swept at 29.70 (4-candle hold); Liquidity Watch: BSL wicked at 29.80; awaiting 3-candle hold; POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [30.58-30.93] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 29.47; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 1017055.57 resting in front of Bullish POI; POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Pure PA: Support-to-Resistance polarity flip @ 1018224.02; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 250102.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Increase the initial break-even activation threshold from 1.0R to 2.0R to allow high-confluence SMC setups to reach extended targets without getting clipped by early trailing stops.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2898.77 (3-candle hold); POI: H4 BULLISH_IFVG [2792.36-2834.80] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2834.80-2921.08] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2813.73; Pure PA: Support-to-Resistance polarity flip @ 2860.87; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 29.70 (4-candle hold); Liquidity Watch: BSL wicked at 29.80; awaiting 3-candle hold; POI: H4 BULLISH_OB [27.99-28.88] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [30.58-30.93] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 29.47; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 1017055.57 resting in front of Bullish POI; POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018670.01; Pure PA: Support-to-Resistance polarity flip @ 1018224.02; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [249860.70-251475.63] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 250102.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 9949.25 (3-candle hold); Liquidity Watch: EQH wicked at 9974.14; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [9974.51-9998.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9962.81; Pure PA: Support-to-Resistance polarity flip @ 9976.50; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ75V**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 2702.60 (5-candle hold); M15 MSS: Bullish body close shift above 2737.93; POI: H1 BULLISH_IFVG [2747.22-2748.95] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2804.46-2814.61] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2748.99; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [2748.36-2758.10] reaches/falls below H4 invalidation 2814.32
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2444.26; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2413.63-2422.22] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2369.43-2449.55] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2401.50; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 86047.24; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [85569.19-85844.60] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [86115.36-86162.85] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 86056.21; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: MACRO_INVALIDATED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [118744.81-120320.59] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120549.27-121074.03] (NO_IDM_NEEDED); MACRO_INVALIDATED: BULLISH entry zone [119573.65-119689.66] reaches/falls below H4 invalidation 122389.10
- **JD50**: H1_M15_UNALIGNED: POI: M15 BULLISH_IFVG [55886.22-55985.92] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [56020.67-56958.03] (NO_IDM_NEEDED)
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 43318.79 (4-candle hold); POI: H4 BULLISH_FVG [41710.04-42248.84] (IDM_SWEPT_CONFIRMED); Inducement Warning: Unswept IDM at 43680.9859 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 43082.91; Pure PA: Support-to-Resistance polarity flip @ 43531.98; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.5 on R_100 with 7.12 pt SL risks $3.56 (3.6%), exceeding $2.00 hard cap.
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [16532.19-16627.10] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16640.45-16774.58] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16629.38
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5457.74 (3-candle hold); POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [5472.79-5501.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5461.46; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

