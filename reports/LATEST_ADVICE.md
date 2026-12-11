# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-11 13:27:48 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 20/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `57` W+L trades (`33W / 24L / 7BE`)
- **Rolling Win Rate**: **57.9%**
- **Profit Factor**: **0.53** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.36**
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HH swept at 3212.15 (4-candle hold); M15 MSS: Bullish body close shift above 3198.39; POI: H4 BULLISH_IFVG [3118.03-3179.41] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3168.77; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.69; awaiting 3-candle hold; Liquidity Watch: PDH wicked at 25.86; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [25.64-25.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 980331.46 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 986913.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 234215.13; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 234544.14; POI: H4 BULLISH_IFVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [234816.18-236695.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 235257.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Mandate that no limit pullback order be executed without a confirmed M15 inducement sweep and at least 3 displacement candles respecting the H4 bias.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 3212.15 (4-candle hold); M15 MSS: Bullish body close shift above 3198.39; POI: H4 BULLISH_IFVG [3118.03-3179.41] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3167.82-3262.75] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 3168.77; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 25.69; awaiting 3-candle hold; Liquidity Watch: PDH wicked at 25.86; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [25.64-25.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; Inducement Warning: Unswept IDM at 980331.46 resting in front of Bullish POI; POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 986913.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 234215.13; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 234544.14; POI: H4 BULLISH_IFVG [232995.96-233939.83] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [234816.18-236695.70] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 235257.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9796.96 (3-candle hold); POI: H4 BULLISH_FVG [9760.55-9790.09] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9801.40-9807.23] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9794.88; Pure PA: Support-to-Resistance polarity flip @ 9806.66; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 2490.60; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [2465.65-2478.92] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2507.03-2518.83] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2497.21; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2274.95-2340.89] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2349.37-2461.38] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2357.82; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 88319.16; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [88149.99-88304.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [88764.96-88891.97] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 88489.04; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 120005.72; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 120055.73; Pure PA: Support-to-Resistance polarity flip @ 120050.75
- **JD50**: H1_M15_UNALIGNED: POI: H4 BEARISH_BREAKER [66132.72-68032.79] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 65975.25; Candlestick Trigger: BULLISH_PIN_BAR
- **R_75**: MACRO_INVALIDATED: Liquidity: P4HL swept at 40695.52 (3-candle hold); POI: H4 BULLISH_IFVG [40478.71-40587.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [40956.47-41162.57] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [40521.07-40600.09] reaches/falls below H4 invalidation 43357.62
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 502.37 (2-candle hold); M15 MSS: Bearish body close shift below 501.86; POI: M15 BULLISH_BREAKER [492.76-497.00] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [501.32-504.71] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 498.48; Pure PA: Support-to-Resistance polarity flip @ 498.28; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 16075.01; awaiting 2-candle hold; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16127.27-16197.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 16072.30
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [5520.72-5572.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5513.03; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

