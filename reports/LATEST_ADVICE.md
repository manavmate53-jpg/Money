# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-09 11:12:48 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity: EQH swept at 3326.42 (3-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [3319.29-3356.40] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3304.01; Pure PA: Support-to-Resistance polarity flip @ 3310.89; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- JD100: H1_M15_UNALIGNED: Liquidity: BSL swept at 25.41 (4-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.91; Pure PA: Support-to-Resistance polarity flip @ 24.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1008051.40 (5-candle hold); POI: M15 BULLISH_OB [1000288.77-1003303.81] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [1004892.97-1005084.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: SSL swept at 244172.89 (4-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [244312.01-245241.36] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Pure PA: Support-to-Resistance polarity flip @ 246661.32; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[1HZ75V] Refine the M15 pullback entry threshold and require wider confirmation candles when trading against higher timeframe macro downtrends.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQH swept at 3326.42 (3-candle hold); POI: H4 BULLISH_FVG [3219.10-3253.71] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [3319.29-3356.40] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3304.01; Pure PA: Support-to-Resistance polarity flip @ 3310.89; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 25.41 (4-candle hold); POI: H4 BULLISH_IFVG [24.41-24.95] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [25.23-26.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 24.91; Pure PA: Support-to-Resistance polarity flip @ 24.83; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1008051.40 (5-candle hold); POI: M15 BULLISH_OB [1000288.77-1003303.81] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [1004892.97-1005084.24] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1001740.95; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 244172.89 (4-candle hold); POI: H4 BULLISH_FVG [241810.13-241983.42] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [244312.01-245241.36] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 244685.87; Pure PA: Support-to-Resistance polarity flip @ 246661.32; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9720.15 (5-candle hold); POI: H4 BULLISH_IFVG [9711.58-9721.74] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 9738.80; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2874.37 (5-candle hold); POI: H4 BULLISH_IFVG [2776.67-2779.92] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2828.79-2874.37] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2791.26; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 2408.74 (4-candle hold); POI: H4 BULLISH_BREAKER [2236.01-2373.90] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2391.91-2403.42] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2385.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 88271.54; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [88114.84-88259.79] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [88584.27-88675.16] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 88271.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [121695.84-123424.13] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [124162.87-124328.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 122826.73; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 67641.78; awaiting 2-candle hold; POI: H4 BULLISH_OB [66132.72-68032.79] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [70123.99-71356.53] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 67641.78
- **R_75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [40478.71-40587.87] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [41754.24-42126.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 41401.46; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 514.55; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [502.18-514.55] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [517.86-519.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 514.55; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 16252.48; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16233.39-16252.48] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16278.04-16340.61] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16217.84; Pure PA: Support-to-Resistance polarity flip @ 16324.11; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5529.96 (2-candle hold); POI: H4 BULLISH_IFVG [5542.90-5545.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5581.73-5615.19] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5544.98; Pure PA: Support-to-Resistance polarity flip @ 5555.60; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

