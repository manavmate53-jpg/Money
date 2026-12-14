# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-14 23:48:01 UTC***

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
- JD75: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_BREAKER [3047.29-3150.72] (NO_IDM_NEEDED)
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 27.63 (5-candle hold); POI: H4 BULLISH_IFVG [25.23-26.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 27.41; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ25V: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2923.28 pt SL risks $14.62 (14.6%), exceeding $2.00 hard cap.
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 256193.27 (5-candle hold); POI: H4 BULLISH_FVG [253128.08-256711.60] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 259762.30; Pure PA: Support-to-Resistance polarity flip @ 260716.76; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.31R <= +0.15R)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BEARISH_BREAKER [3047.29-3150.72] (NO_IDM_NEEDED)
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 27.63 (5-candle hold); POI: H4 BULLISH_IFVG [25.23-26.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 27.41; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ25V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.005 on 1HZ25V with 2923.28 pt SL risks $14.62 (14.6%), exceeding $2.00 hard cap.
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 256193.27 (5-candle hold); POI: H4 BULLISH_FVG [253128.08-256711.60] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 259762.30; Pure PA: Support-to-Resistance polarity flip @ 260716.76; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ50V: blocked setup (k=20 win_rate=40.0% < 55% or avg_r=+0.31R <= +0.15R)
- **1HZ10V**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on 1HZ10V with 11.00 pt SL risks $2.20 (2.2%), exceeding $2.00 hard cap.
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_FVG [2819.81-2824.59] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2840.54-2875.66] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2821.77; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2210.51 (3-candle hold); M15 MSS: Bullish body close shift above 2140.38; POI: M15 BULLISH_IFVG [2218.32-2219.17] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [2261.89-2350.90] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 2261.89; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 87242.46 (4-candle hold); POI: M15 BULLISH_IFVG [87193.53-87224.10] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_IFVG [87396.59-87476.08] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 87314.48; Pure PA: Support-to-Resistance polarity flip @ 87274.03; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [118320.78-118854.17] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 117564.17; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 65406.75; awaiting 2-candle hold; Liquidity: PDH swept at 65634.84 (4-candle hold); POI: H4 BULLISH_IFVG [64718.04-65065.16] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [65872.82-66003.22] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 65264.22; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [42427.35-43547.78] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [44280.43-44297.16] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43684.20; Pure PA: Support-to-Resistance polarity flip @ 44177.08; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 477.07; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [468.57-472.64] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [468.57-483.79] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 470.49; Pure PA: Support-to-Resistance polarity flip @ 484.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: POI: H1 BULLISH_OB [16017.26-16059.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16027.14-16031.86] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16044.64
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 5429.71; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [5409.72-5417.68] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [5429.71-5453.95] (NO_IDM_NEEDED); Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on CRASH1000: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.05R <= +0.15R)

