# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-11-29 16:02:50 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 8/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `6` W+L trades (`1W / 5L / 7BE`)
- **Rolling Win Rate**: **16.7%**
- **Profit Factor**: **0.10** (Target: $\ge 1.50$)
- **Max Drawdown**: **4.7%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$95.33**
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
- JD75: H1_M15_UNALIGNED: Anti-Revenge Shield: Blocked re-entry on JD75 (1.5h < 2.0h post-SL cooldown)
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 37.63 (4-candle hold); POI: H4 BULLISH_FVG [36.40-36.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.53; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 937975.04; awaiting 2-candle hold; POI: H4 BULLISH_OB [919114.79-928912.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 934300.03
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231413.99-231753.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 230370.22; Pure PA: Support-to-Resistance polarity flip @ 231809.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD75] Require IDM sweep + minimum 2-candle confirmation and enforce 2h cooldown on JD75.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Anti-Revenge Shield: Blocked re-entry on JD75 (1.5h < 2.0h post-SL cooldown)
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 37.63 (4-candle hold); POI: H4 BULLISH_FVG [36.40-36.58] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [36.92-37.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 36.53; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.45R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 937975.04; awaiting 2-candle hold; POI: H4 BULLISH_OB [919114.79-928912.69] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 934300.03
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [225299.45-229714.44] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [231413.99-231753.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 230370.22; Pure PA: Support-to-Resistance polarity flip @ 231809.32; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9726.10 (4-candle hold); POI: H4 BULLISH_IFVG [9727.05-9733.93] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [9749.54-9766.21] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9758.04; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 3391.16 (3-candle hold); POI: H4 BULLISH_IFVG [3293.04-3305.34] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [3452.67-3496.75] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3346.71; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: SSL swept at 1935.52 (4-candle hold); Liquidity: BSL swept at 1958.80 (3-candle hold); POI: H4 BULLISH_FVG [1882.67-1934.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1935.52-2028.89] (CLEAR_DIRECT_POI); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [88791.52-89157.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [89203.70-89233.83] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 89233.83; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [121323.83-121596.94] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [121740.40-121926.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 121323.83; Pure PA: Support-to-Resistance polarity flip @ 121926.72; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: EQL swept at 78183.71 (4-candle hold); POI: H4 BULLISH_IFVG [77705.63-78159.92] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [79410.14-79411.04] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Liquidity: SSL swept at 42241.66 (4-candle hold); POI: H4 BULLISH_FVG [40718.84-42630.73] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42719.43-43342.95] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 43001.11; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_100**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [352.84-358.57] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [359.60-370.64] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 360.42
- **BOOM1000**: H1_M15_UNALIGNED: POI: M15 BULLISH_OB [15586.13-15600.14] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [15657.46-15810.37] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15657.20
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: BSL swept at 5627.82 (2-candle hold); POI: H4 BULLISH_FVG [5610.35-5625.63] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5627.82-5644.09] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 5610.35; Pure PA: Support-to-Resistance polarity flip @ 5623.48; MACRO_INVALIDATED: BEARISH entry zone [5635.04-5636.87] reaches/exceeds H4 invalidation 5613.91

