# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-15 00:27:49 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [2958.47-2964.15] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2972.95; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 26.90; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 27.04; POI: H4 BULLISH_IFVG [25.23-26.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [1014434.30-1015560.84] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.51R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 262036.28 (2-candle hold); POI: H4 BULLISH_FVG [258920.62-261247.50] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 259762.30; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [2958.47-2964.15] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2972.95; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 26.90; awaiting 3-candle hold; M15 MSS: Bearish body close shift below 27.04; POI: H4 BULLISH_IFVG [25.23-26.60] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [997634.61-1003359.08] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [1014434.30-1015560.84] (NO_IDM_NEEDED); k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.51R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 262036.28 (2-candle hold); POI: H4 BULLISH_FVG [258920.62-261247.50] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 259762.30; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9773.82-9812.33] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [9873.77-9876.66] (CLEAR_DIRECT_POI); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.40R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 2844.26; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [2826.48-2828.32] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2840.54-2875.66] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2832.50; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 2246.69 (2-candle hold); M15 MSS: Bullish body close shift above 2140.38; POI: H4 BULLISH_OB [2104.06-2192.08] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2261.89-2350.90] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2209.98; Pure PA: Support-to-Resistance polarity flip @ 2261.89; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: SSL wicked at 87242.46; awaiting 3-candle hold; POI: M15 BULLISH_IFVG [87193.53-87224.10] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [87396.59-87476.08] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 87202.41
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [116573.09-117686.00] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [118320.78-118854.17] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 117564.17; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity: PDH swept at 65503.70 (4-candle hold); POI: H4 BULLISH_IFVG [64718.04-65065.16] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [65634.84-66180.67] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 64258.44; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [42427.35-43547.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [44073.49-44177.08] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43684.20; Pure PA: Support-to-Resistance polarity flip @ 44177.08; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [465.60-473.18] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [468.57-483.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 470.49; Pure PA: Support-to-Resistance polarity flip @ 472.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BEARISH_IFVG [16027.14-16031.86] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 16034.62; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_OB [5425.18-5437.32] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5429.71-5453.95] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 5453.95; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)

