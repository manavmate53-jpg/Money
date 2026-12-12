# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-12 05:57:34 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 21/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `59` W+L trades (`35W / 24L / 7BE`)
- **Rolling Win Rate**: **59.3%**
- **Profit Factor**: **0.55** (Target: $\ge 1.50$)
- **Max Drawdown**: **9.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.89**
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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3020.89; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [3024.34-3031.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3088.58; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: PDH swept at 26.30 (3-candle hold); POI: H1 BULLISH_BREAKER [25.30-25.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.22; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 986844.17 (4-candle hold); M15 MSS: Bullish body close shift above 986748.65; POI: H4 BULLISH_IFVG [980883.30-982709.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 985889.28; Pure PA: Support-to-Resistance polarity flip @ 986913.59; MACRO_INVALIDATED: BEARISH SL 990199.50 sits beyond H4 invalidation 988903.86
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 237053.89; awaiting 2-candle hold; POI: H4 BULLISH_FVG [231897.17-234166.65] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [238079.84-239019.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 237053.89; Pure PA: Support-to-Resistance polarity flip @ 238744.91; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Refine the trailing profit-lock ratchet to require at least 1.0R expansion before moving stop-loss to +0.25R, preventing premature exits on high-volatility Jump indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 3020.89; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [3024.34-3031.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3094.84-3212.50] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 3088.58; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: PDH swept at 26.30 (3-candle hold); POI: H1 BULLISH_BREAKER [25.30-25.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [26.41-26.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 26.22; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: H1_BSL swept at 986844.17 (4-candle hold); M15 MSS: Bullish body close shift above 986748.65; POI: H4 BULLISH_IFVG [980883.30-982709.27] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [987192.90-988392.23] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 985889.28; Pure PA: Support-to-Resistance polarity flip @ 986913.59; MACRO_INVALIDATED: BEARISH SL 990199.50 sits beyond H4 invalidation 988903.86
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 237053.89; awaiting 2-candle hold; POI: H4 BULLISH_FVG [231897.17-234166.65] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [238079.84-239019.51] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 237053.89; Pure PA: Support-to-Resistance polarity flip @ 238744.91; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [9792.20-9796.96] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9801.40-9807.23] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9799.33; Pure PA: Support-to-Resistance polarity flip @ 9796.96; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2505.43 (2-candle hold); POI: H1 BULLISH_IFVG [2490.73-2492.03] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [2490.60-2497.92] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2490.60; Pure PA: Support-to-Resistance polarity flip @ 2518.83; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2280.15; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [2247.58-2304.45] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [2328.00-2442.16] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2288.93; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 88313.38; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [88312.31-88367.49] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [88426.77-88455.12] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 88474.64; Pure PA: Support-to-Resistance polarity flip @ 88489.04; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [119064.99-120080.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [120579.57-120953.58] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 120443.84; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: BSL swept at 66998.37 (3-candle hold); POI: H4 BULLISH_FVG [65872.82-66003.22] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [66132.72-68032.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 66377.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [40953.69-41952.82] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [42427.35-43547.78] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41926.97; Pure PA: Support-to-Resistance polarity flip @ 41964.23; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 481.96 (5-candle hold); POI: H1 BULLISH_FVG [489.25-489.72] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [488.20-497.66] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 493.03; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 16145.23 (4-candle hold); POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16223.44; Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 5524.51; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5519.21-5524.51] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [5520.72-5572.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5524.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

