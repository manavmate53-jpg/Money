# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-15 01:23:07 UTC***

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
- JD75: H1_M15_UNALIGNED: POI: H4 BEARISH_BREAKER [3047.29-3150.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2972.95
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [25.23-26.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 27.03
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 1017980.46; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.11R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [258920.62-261247.50] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 260799.22; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H4 BEARISH_BREAKER [3047.29-3150.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2972.95
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [25.23-26.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 27.03
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 1017980.46; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.11R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [258920.62-261247.50] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 260799.22; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; Inducement Warning: Unswept IDM at 9717.29 resting in front of Bullish POI
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [2779.92-2859.10] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2840.54-2875.66] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2832.50; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2246.69 (3-candle hold); POI: H4 BULLISH_OB [2104.06-2192.08] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2261.89-2350.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2209.98; Pure PA: Support-to-Resistance polarity flip @ 2261.89; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 87242.46 (4-candle hold); POI: M15 BULLISH_OB [87042.86-87146.85] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [87396.59-87476.08] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 87242.46; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: MACRO_INVALIDATED: Liquidity: EQL swept at 116872.97 (2-candle hold); POI: H1 BULLISH_IFVG [116541.85-116809.74] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [118744.81-120320.59] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [116702.06-116783.47] reaches/falls below H4 invalidation 120320.59
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 65406.75; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [64718.04-65065.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [65634.84-66180.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 65488.92; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: PDH swept at 43781.26 (2-candle hold); POI: H4 BULLISH_IFVG [42427.35-43547.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [44073.49-44177.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43684.20; Pure PA: Support-to-Resistance polarity flip @ 44138.93; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [461.71-472.19] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [468.57-483.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 470.49; Pure PA: Support-to-Resistance polarity flip @ 472.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 16036.75; awaiting 2-candle hold; POI: H1 BULLISH_IFVG [16011.19-16027.37] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16035.64-16127.27] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16099.85; Candlestick Trigger: BULLISH_ENGULFING
- **CRASH1000**: MACRO_INVALIDATED: Liquidity: SSL swept at 5453.95 (2-candle hold); POI: H4 BULLISH_IFVG [5429.71-5453.95] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [5501.32-5501.38] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 5453.95; MACRO_INVALIDATED: BULLISH entry zone [5451.99-5453.78] reaches/falls below H4 invalidation 5486.56

