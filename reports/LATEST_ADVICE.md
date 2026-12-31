# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-31 16:27:51 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 40/30)`
- **Simulation Epoch**: `#1`
- **Resolved Sample**: `83` W+L trades (`49W / 34L / 7BE`)
- **Rolling Win Rate**: **59.0%**
- **Profit Factor**: **0.70** (Target: $\ge 1.50$)
- **Max Drawdown**: **13.0%** (Target: $\le 10.0\%$)
- **Active Bankroll**: **$90.72**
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
- JD75: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3018.13 (5-candle hold); POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2936.01-2942.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2873.05; Pure PA: Support-to-Resistance polarity flip @ 2905.97; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [49.05-50.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [52.32-54.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 52.02; Pure PA: Support-to-Resistance polarity flip @ 52.51; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 982737.36; awaiting 2-candle hold; Liquidity: BSL swept at 983400.33 (2-candle hold); POI: H4 BULLISH_OB [974416.44-981252.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [985079.18-987187.30] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 987187.30; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [273548.33-275603.53] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [276501.09-278797.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 274866.49; Pure PA: Support-to-Resistance polarity flip @ 276820.43; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 3018.13 (5-candle hold); POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [2936.01-2942.97] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2873.05; Pure PA: Support-to-Resistance polarity flip @ 2905.97; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [49.05-50.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [52.32-54.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 52.02; Pure PA: Support-to-Resistance polarity flip @ 52.51; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 982737.36; awaiting 2-candle hold; Liquidity: BSL swept at 983400.33 (2-candle hold); POI: H4 BULLISH_OB [974416.44-981252.27] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [985079.18-987187.30] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 981252.27; Pure PA: Support-to-Resistance polarity flip @ 987187.30; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.75R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_OB [273548.33-275603.53] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [276501.09-278797.60] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 274866.49; Pure PA: Support-to-Resistance polarity flip @ 276820.43; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [9756.87-9758.49] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 9758.49; Entry Mode: MARKET_CONFIRMATION (H4+H1+M15 aligned band <= 0.50*M15_ATR, dist=1.94, H4 conf=0.87); k-NN Analog Gate on 1HZ10V: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.26R <= +0.15R)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 2630.55 (3-candle hold); Liquidity Watch: P4HH wicked at 2645.07; awaiting 3-candle hold; POI: H1 BULLISH_IFVG [2609.49-2623.09] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [2618.07-2669.60] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2641.12; Pure PA: Support-to-Resistance polarity flip @ 2662.18; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2608.36-2648.56] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 2656.13 resting in front of Bearish POI; Pure PA: Resistance-to-Support polarity flip @ 2635.79; Pure PA: Support-to-Resistance polarity flip @ 2648.56; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 85924.58; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [85767.15-85789.36] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [86115.36-86162.85] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 86056.02
- **JD25**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.01 on JD25 with 419.45 pt SL (x1.50 Jump gap buffer=629.18 pt) risks $6.29 (6.3%), exceeding $2.00 hard cap.
- **JD50**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 62863.73 (5-candle hold); M15 MSS: Bullish body close shift above 63374.69; POI: H4 BULLISH_IFVG [64621.83-64691.15] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [65403.67-66184.69] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 64056.81; Pure PA: Support-to-Resistance polarity flip @ 64838.11; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: MACRO_INVALIDATED: Liquidity: BSL swept at 43237.30 (2-candle hold); M15 MSS: Bearish body close shift below 43194.90; POI: H4 BULLISH_BREAKER [41856.20-43192.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BEARISH entry zone [43220.13-43325.68] reaches/exceeds H4 invalidation 41917.92
- **R_100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_BREAKER [300.36-305.57] (CLEAR_DIRECT_POI); POI: M15 BEARISH_OB [305.24-309.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 307.39; Pure PA: Support-to-Resistance polarity flip @ 309.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 15884.72; POI: H1 BULLISH_IFVG [15854.52-15868.13] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [15939.31-16045.13] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 15873.93; k-NN Analog Gate on BOOM1000: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: SSL swept at 5449.92 (3-candle hold); POI: H4 BULLISH_BREAKER [5414.82-5453.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5465.74-5497.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5458.00; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS

