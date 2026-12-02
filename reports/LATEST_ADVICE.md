# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-02 17:07:20 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 11/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `25` W+L trades (`14W / 11L / 7BE`)
- **Rolling Win Rate**: **56.0%**
- **Profit Factor**: **0.40** (Target: $\ge 1.50$)
- **Max Drawdown**: **7.4%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$93.60**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 4090.18 (5-candle hold); POI: H4 BULLISH_OB [3814.12-3913.36] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [4101.32-4113.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3913.36; Pure PA: Support-to-Resistance polarity flip @ 3994.89; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 28.31 (4-candle hold); POI: M15 BULLISH_IFVG [28.73-28.79] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [29.56-29.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 29.16; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 963125.10; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [962059.34-963653.25] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [963154.06-966340.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 962059.34; Pure PA: Support-to-Resistance polarity flip @ 964147.93; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 224394.82 (4-candle hold); POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [225466.76-226264.65] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 226264.65; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD100] Enforce minimum hold time before break-even activation on Jump Indices to prevent premature stopouts on minor retracements.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 4090.18 (5-candle hold); POI: H4 BULLISH_OB [3814.12-3913.36] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [4101.32-4113.60] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 3913.36; Pure PA: Support-to-Resistance polarity flip @ 3994.89; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 28.31 (4-candle hold); POI: M15 BULLISH_IFVG [28.73-28.79] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [29.56-29.89] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 29.16; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 963125.10; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [962059.34-963653.25] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [963154.06-966340.28] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 962059.34; Pure PA: Support-to-Resistance polarity flip @ 964147.93; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 224394.82 (4-candle hold); POI: H4 BULLISH_OB [221342.26-224189.13] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [225466.76-226264.65] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 226264.65; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9722.53 (2-candle hold); POI: H4 BULLISH_IFVG [9712.27-9737.88] (NO_IDM_NEEDED); POI: H1 BEARISH_IFVG [9732.03-9747.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 9732.30; Pure PA: Support-to-Resistance polarity flip @ 9747.54; k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=40.0% < 42% or avg_r=+0.40R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDH swept at 3169.18 (2-candle hold); POI: H4 BULLISH_IFVG [3132.77-3136.43] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [3228.68-3293.53] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 3145.86; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2062.96-2071.64] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [2097.51-2098.26] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2088.74; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [89331.57-89639.30] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [89761.95-89978.33] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 89672.56; Pure PA: Support-to-Resistance polarity flip @ 89805.47; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 492.70 pt SL (x1.50 Jump gap buffer=739.05 pt) risks $7.39 (7.4%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 72082.56 (2-candle hold); POI: H1 BULLISH_OB [71883.74-72661.64] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [72109.59-75214.82] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 72160.42; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [41246.87-41303.03] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [41756.20-43016.63] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 41387.47; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [365.60-378.64] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [387.92-391.01] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 382.35; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [15957.02-15989.52] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [15989.52-16117.12] (IDM_SWEPT_CONFIRMED); Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=25.0% < 42% or avg_r=-0.12R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5529.55 (3-candle hold); POI: H1 BULLISH_FVG [5537.85-5546.03] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5548.31-5565.66] (NO_IDM_NEEDED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

