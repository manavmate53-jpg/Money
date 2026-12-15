# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-15 03:18:00 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_IFVG [2941.07-3061.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2935.82; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 26.90; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [25.23-26.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 27.03; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1017980.46 (3-candle hold); POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [1016861.90-1016938.56] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [255505.82-258920.62] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [265752.28-265820.24] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 263590.86

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_IFVG [2941.07-3061.80] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2935.82; Candlestick Trigger: BEARISH_ENGULFING; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 26.90; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [25.23-26.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 27.03; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1017980.46 (3-candle hold); POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [1016861.90-1016938.56] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [255505.82-258920.62] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [265752.28-265820.24] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 263590.86
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 9884.16 (3-candle hold); POI: H4 BULLISH_OB [9773.82-9812.33] (CLEAR_DIRECT_POI); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 2844.26; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [2715.10-2766.46] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2840.54-2875.66] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2821.77; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2246.69 (2-candle hold); POI: H4 BULLISH_OB [2104.06-2192.08] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2261.89-2350.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2209.98; Pure PA: Support-to-Resistance polarity flip @ 2261.89; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 87042.86 (3-candle hold); POI: M15 BULLISH_IFVG [87070.61-87110.42] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [87213.25-87351.78] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 87176.16; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 115942.64 resting in front of Bullish POI; POI: H4 BEARISH_OB [118744.81-120320.59] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 116877.03; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [64718.04-65065.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [65872.82-66003.22] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 65740.23; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 42971.39 (2-candle hold); POI: H4 BULLISH_IFVG [42427.35-43547.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [43106.08-43961.33] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 42966.39; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 478.54 (3-candle hold); POI: H1 BULLISH_FVG [461.71-472.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [468.57-483.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 470.49; Pure PA: Support-to-Resistance polarity flip @ 472.56; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **BOOM1000**: MACRO_INVALIDATED: Liquidity: P4HH swept at 16085.67 (2-candle hold); POI: H1 BULLISH_OB [15985.67-16011.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16093.87-16112.51] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16083.61; Pure PA: Support-to-Resistance polarity flip @ 16099.85; MACRO_INVALIDATED: BEARISH SL 16125.54 sits beyond H4 invalidation 16120.44
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5429.71-5453.95] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5501.32-5501.38] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

