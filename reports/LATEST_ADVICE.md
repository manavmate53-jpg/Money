# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-09 14:37:56 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 18/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `52` W+L trades (`31W / 21L / 7BE`)
- **Rolling Win Rate**: **59.6%**
- **Profit Factor**: **0.57** (Target: $\ge 1.50$)
- **Max Drawdown**: **8.9%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$92.23**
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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3219.10-3253.71] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3264.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: MACRO_INVALIDATED: Liquidity: P4HH swept at 25.44 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.31; MACRO_INVALIDATED: BEARISH entry zone [25.86-25.97] reaches/exceeds H4 invalidation 25.71
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 995201.16 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [1002883.62-1003528.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Pure PA: Support-to-Resistance polarity flip @ 1001242.73; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: SSL swept at 244172.89 (2-candle hold); POI: H1 BULLISH_OB [241710.57-243352.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [244312.01-245241.36] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Pure PA: Support-to-Resistance polarity flip @ 244172.89; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the M15 pullback entry threshold and require wider confirmation candles when trading against higher timeframe macro downtrends.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [3190.27-3226.23] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [3219.10-3253.71] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 3264.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: MACRO_INVALIDATED: Liquidity: P4HH swept at 25.44 (3-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.31; MACRO_INVALIDATED: BEARISH entry zone [25.86-25.97] reaches/exceeds H4 invalidation 25.71
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 995201.16 resting in front of Bullish POI; POI: M15 BEARISH_IFVG [1002883.62-1003528.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Pure PA: Support-to-Resistance polarity flip @ 1001242.73; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 244172.89 (2-candle hold); POI: H1 BULLISH_OB [241710.57-243352.43] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [244312.01-245241.36] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Pure PA: Support-to-Resistance polarity flip @ 244172.89; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 9777.72; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [9711.58-9721.74] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 9752.65; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2849.31 (3-candle hold); POI: H4 BULLISH_IFVG [2776.67-2779.92] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2828.79-2874.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2791.26; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2372.11 (2-candle hold); POI: H4 BULLISH_OB [2274.95-2340.89] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [2380.67-2392.03] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2340.89; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: MACRO_INVALIDATED: Liquidity: PDL swept at 88310.54 (4-candle hold); M15 MSS: Bullish body close shift above 88401.95; POI: H1 BULLISH_OB [88149.99-88304.74] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [88584.27-88675.16] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 88564.29; Pure PA: Support-to-Resistance polarity flip @ 88697.27; MACRO_INVALIDATED: BULLISH entry zone [88442.97-88479.81] reaches/falls below H4 invalidation 88631.13
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 122794.04 (3-candle hold); POI: H4 BULLISH_OB [121695.84-123424.13] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [123425.90-124257.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 122826.73; Pure PA: Support-to-Resistance polarity flip @ 123425.90; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 66132.72; awaiting 2-candle hold; POI: H4 BEARISH_OB [67641.78-69464.42] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 66924.06
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [41695.87-41790.49] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [42459.83-42813.70] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 42193.92; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 521.52 (5-candle hold); POI: H4 BULLISH_OB [478.26-493.13] (CLEAR_DIRECT_POI); POI: H1 BEARISH_FVG [514.09-514.51] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 511.27; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [16035.64-16127.27] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16217.84; Pure PA: Support-to-Resistance polarity flip @ 16252.48; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [5471.65-5500.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [5581.73-5615.19] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5529.96; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

