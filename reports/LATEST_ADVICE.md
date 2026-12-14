# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-14 19:57:37 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 3030.55; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2941.07-3061.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2972.95; Pure PA: Support-to-Resistance polarity flip @ 3096.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 27.41; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 27.39; POI: H4 BULLISH_IFVG [25.23-26.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED)
- 1HZ25V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 1005029.46; POI: H4 BULLISH_IFVG [993857.77-994866.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1001946.27; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.04R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 257423.56; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [253128.08-256711.60] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [257064.60-259071.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 255118.57; Pure PA: Support-to-Resistance polarity flip @ 257423.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[JD10] Enforce mandatory candle close confirmation past the M15 inducement level prior to limit order activation, and widen trailing profit-lock activation threshold to prevent premature stops on synthetic index noise.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: BSL wicked at 3030.55; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [2941.07-3061.80] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [3047.29-3150.72] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Resistance-to-Support polarity flip @ 2972.95; Pure PA: Support-to-Resistance polarity flip @ 3096.19; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 27.41; awaiting 3-candle hold; M15 MSS: Bullish body close shift above 27.39; POI: H4 BULLISH_IFVG [25.23-26.60] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [26.67-28.14] (IDM_SWEPT_CONFIRMED)
- **1HZ25V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; M15 MSS: Bullish body close shift above 1005029.46; POI: H4 BULLISH_IFVG [993857.77-994866.22] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1000893.00-1006450.19] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1001946.27; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.04R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 257423.56; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [253128.08-256711.60] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [257064.60-259071.73] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 255118.57; Pure PA: Support-to-Resistance polarity flip @ 257423.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [9773.82-9812.33] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 2767.76; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2692.43-2748.70] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [2840.54-2875.66] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2821.77
- **1HZ100V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_IFVG [2179.45-2216.22] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2166.70; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.49R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity: SSL swept at 87242.46 (3-candle hold); Liquidity Watch: P4HH wicked at 87379.24; awaiting 3-candle hold; POI: M15 BULLISH_BREAKER [87219.67-87282.74] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [87404.40-87439.27] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 87274.03; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD25**: H1_M15_UNALIGNED: Liquidity Watch: EQL wicked at 118980.98; awaiting 2-candle hold; Liquidity: P4HH swept at 119440.94 (3-candle hold); POI: H4 BULLISH_OB [115451.19-116740.32] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [118921.70-119688.20] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 118320.78; Pure PA: Support-to-Resistance polarity flip @ 118854.17; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 65321.40 (3-candle hold); POI: H4 BULLISH_IFVG [64718.04-65065.16] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [65872.82-66003.22] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 64573.31; k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 44784.36 (3-candle hold); POI: H4 BULLISH_IFVG [42427.35-43547.78] (NO_IDM_NEEDED); POI: M15 BEARISH_IFVG [44771.14-44826.93] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 454.16 (2-candle hold); POI: M15 BULLISH_OB [452.23-457.78] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [469.78-476.15] (CLEAR_DIRECT_POI); Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 16056.45; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 16073.58; POI: H1 BULLISH_OB [16017.26-16059.35] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16093.87-16112.51] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 16099.85; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5417.68 (2-candle hold); M15 MSS: Bullish body close shift above 5409.72; POI: H1 BULLISH_IFVG [5409.72-5417.68] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [5429.71-5453.95] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

