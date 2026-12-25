# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-25 01:28:08 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2807.01 (4-candle hold); M15 MSS: Bullish body close shift above 2861.28; POI: H4 BULLISH_BREAKER [2834.80-2921.08] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [2903.21-2957.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2880.77; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity: BSL swept at 31.88 (4-candle hold); POI: H4 BULLISH_OB [29.47-30.58] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [31.95-32.48] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 31.48; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [1017971.07-1018039.83] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Pure PA: Support-to-Resistance polarity flip @ 1018224.02; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 249058.99 (3-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 251399.14; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.29R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Maintain strict limit pullback execution thresholds on CRASH1000 while ensuring M15 structural displacement validates entry candles.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 2807.01 (4-candle hold); M15 MSS: Bullish body close shift above 2861.28; POI: H4 BULLISH_BREAKER [2834.80-2921.08] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [2903.21-2957.09] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2880.77; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 31.88 (4-candle hold); POI: H4 BULLISH_OB [29.47-30.58] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [31.95-32.48] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 31.48; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: POI: H1 BULLISH_IFVG [1017971.07-1018039.83] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [1020033.94-1030679.51] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1018412.14; Pure PA: Support-to-Resistance polarity flip @ 1018224.02; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 249058.99 (3-candle hold); POI: H4 BULLISH_IFVG [245400.84-247397.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 251399.14; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.29R <= +0.15R)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [9919.57-9946.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9959.04; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 2814.59; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 2737.08; POI: H4 BULLISH_IFVG [2804.46-2814.61] (NO_IDM_NEEDED); Inducement Warning: Unswept IDM at 2954.62 resting in front of Bearish POI; Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2792.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2444.26 (3-candle hold); POI: H4 BULLISH_IFVG [2413.63-2422.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2449.92-2459.47] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2444.26; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [85331.61-85375.84] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [85767.15-85789.36] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 120833.95; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; M15 MSS: Bullish body close shift above 120263.61; POI: H1 BULLISH_IFVG [120621.26-120806.48] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [120835.43-123090.28] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 120544.33; Pure PA: Support-to-Resistance polarity flip @ 120940.63; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 59150.33; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [57924.14-58408.15] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [58408.15-59377.17] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 59529.11; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 44206.76; awaiting 2-candle hold; POI: H4 BULLISH_FVG [43684.09-44008.33] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 44019.06; Pure PA: Support-to-Resistance polarity flip @ 44008.33
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [335.61-338.10] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 418.06 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 340.44; Pure PA: Support-to-Resistance polarity flip @ 340.44; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 16492.15; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 16052.411 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [16512.34-16532.19] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16492.15; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5424.80-5469.81] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [5463.44-5481.55] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5442.89; Pure PA: Support-to-Resistance polarity flip @ 5461.46; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

