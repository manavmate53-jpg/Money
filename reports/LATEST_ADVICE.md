# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-15 04:12:40 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 24/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `66` W+L trades (`40W / 26L / 7BE`)
- **Rolling Win Rate**: **60.6%**
- **Profit Factor**: **0.54** (Target: $\ge 1.50$)
- **Max Drawdown**: **11.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$89.48**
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
- JD75: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 2935.82 (3-candle hold); POI: M15 BULLISH_IFVG [2942.92-2952.77] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BULLISH entry zone [2941.65-2953.35] reaches/falls below H4 invalidation 3254.29
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [26.32-26.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 27.03; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1017980.46 (4-candle hold); POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [1015282.64-1018483.29] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 262747.50

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: H1_SSL swept at 2935.82 (3-candle hold); POI: M15 BULLISH_IFVG [2942.92-2952.77] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BULLISH entry zone [2941.65-2953.35] reaches/falls below H4 invalidation 3254.29
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [26.32-26.90] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 27.03; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1017980.46 (4-candle hold); POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [1015282.64-1018483.29] (NO_IDM_NEEDED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 262747.50
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9884.16 (4-candle hold); POI: H4 BULLISH_OB [9773.82-9812.33] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [9848.23-9850.07] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9830.39; Pure PA: Support-to-Resistance polarity flip @ 9867.50; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_BREAKER [2779.92-2859.10] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2840.54-2875.66] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2832.50
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [2104.06-2192.08] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2226.49-2287.23] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2261.89; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 87042.86; awaiting 3-candle hold; POI: H4 BEARISH_FVG [87092.02-87176.16] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 87213.25
- **JD25**: MACRO_INVALIDATED: Liquidity Watch: PDL wicked at 115942.64; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [116140.51-116154.77] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [116191.47-117496.69] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 116619.30; MACRO_INVALIDATED: BULLISH SL 115825.99 sits beyond H4 invalidation 115909.75
- **JD50**: H1_M15_UNALIGNED: Liquidity: BSL swept at 65644.72 (2-candle hold); POI: H4 BULLISH_IFVG [64718.04-65065.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [65872.82-66003.22] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 64258.44; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 43143.77; awaiting 2-candle hold; POI: H4 BULLISH_IFVG [42427.35-43547.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [43106.08-43961.33] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 42966.39; Pure PA: Support-to-Resistance polarity flip @ 43934.26; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 478.54 (4-candle hold); POI: H1 BULLISH_FVG [461.71-472.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [468.57-483.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 470.49; Pure PA: Support-to-Resistance polarity flip @ 484.43; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 16087.68 (4-candle hold); Liquidity Watch: P4HH wicked at 16121.89; awaiting 2-candle hold; POI: H4 BULLISH_FVG [16085.67-16090.48] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16085.67; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5429.71-5453.95] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5501.32-5501.38] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

