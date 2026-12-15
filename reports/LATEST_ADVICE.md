# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-15 08:23:21 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2902.69; awaiting 3-candle hold; POI: H4 BEARISH_IFVG [2941.07-3061.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2916.30
- JD100: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 25.73; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.49; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1018973.10 (4-candle hold); POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [1013537.60-1014838.12] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: PDH swept at 263590.86 (4-candle hold); POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [263094.89-264025.69] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 259762.30; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2902.69; awaiting 3-candle hold; POI: H4 BEARISH_IFVG [2941.07-3061.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2916.30
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 25.73; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [24.41-24.95] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 25.23; Pure PA: Support-to-Resistance polarity flip @ 25.49; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 1018973.10 (4-candle hold); POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); POI: M15 BEARISH_BREAKER [1013537.60-1014838.12] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 263590.86 (4-candle hold); POI: H4 BULLISH_OB [255505.82-258920.62] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [263094.89-264025.69] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 259762.30; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 9826.74; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9773.82-9812.33] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [9829.72-9848.90] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9824.18; Pure PA: Support-to-Resistance polarity flip @ 9849.59; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2877.70 (3-candle hold); POI: H4 BULLISH_BREAKER [2779.92-2859.10] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2847.32; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 2259.34 (5-candle hold); POI: H4 BULLISH_OB [2104.06-2192.08] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [2261.89-2350.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2254.62; Pure PA: Support-to-Resistance polarity flip @ 2261.89; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: POI: M15 BULLISH_FVG [86812.52-86813.95] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [87176.16-87367.15] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 86986.19
- **JD25**: H1_M15_UNALIGNED: Liquidity: EQL swept at 115926.20 (4-candle hold); POI: M15 BULLISH_IFVG [116023.41-116054.93] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 121287.1 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 116619.30; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 65369.73; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [64718.04-65065.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [65872.82-66003.22] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 65488.92; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: MACRO_INVALIDATED: Liquidity: EQH swept at 42752.87 (2-candle hold); POI: H1 BULLISH_IFVG [42223.92-42665.04] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [42756.60-42971.39] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 42793.41; MACRO_INVALIDATED: BEARISH entry zone [42665.58-42754.14] reaches/exceeds H4 invalidation 41375.27
- **R_100**: MACRO_INVALIDATED: Liquidity: BSL swept at 470.49 (2-candle hold); POI: H4 BEARISH_FVG [468.57-483.79] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BEARISH entry zone [465.10-466.45] reaches/exceeds H4 invalidation 452.23
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: EQH swept at 16158.51 (2-candle hold); POI: H4 BULLISH_OB [16011.21-16085.67] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [16144.32-16274.73] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16084.80; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_BSL wicked at 5477.32; awaiting 2-candle hold; M15 MSS: Bearish body close shift below 5469.81; POI: H4 BULLISH_IFVG [5429.71-5453.95] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [5461.02-5466.64] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 5453.95; Candlestick Trigger: BEARISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

