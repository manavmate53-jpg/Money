# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-31 12:43:20 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3018.13; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2875.89-2987.86] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2965.67; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: SSL swept at 50.50 (4-candle hold); POI: H4 BULLISH_FVG [49.05-50.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [52.32-54.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 51.77; Pure PA: Support-to-Resistance polarity flip @ 52.51; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=-0.23R <= +0.15R)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 987187.30; awaiting 2-candle hold; POI: H4 BULLISH_OB [974416.44-981252.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [990690.04-990724.12] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 986694.96; Pure PA: Support-to-Resistance polarity flip @ 990481.71; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ50V: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 278797.60; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [275057.87-276820.43] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [280046.18-280154.44] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 279972.51; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 3018.13; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2875.89-2987.86] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2965.67; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: SSL swept at 50.50 (4-candle hold); POI: H4 BULLISH_FVG [49.05-50.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [52.32-54.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 51.77; Pure PA: Support-to-Resistance polarity flip @ 52.51; k-NN Analog Gate on JD100: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=-0.23R <= +0.15R)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 987187.30; awaiting 2-candle hold; POI: H4 BULLISH_OB [974416.44-981252.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [990690.04-990724.12] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 986694.96; Pure PA: Support-to-Resistance polarity flip @ 990481.71; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 278797.60; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [275057.87-276820.43] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [280046.18-280154.44] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 279972.51; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [9764.62-9767.25] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [9816.83-9848.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9770.29; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BEARISH_OB [2618.07-2669.60] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2596.12; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2632.72 (2-candle hold); POI: H4 BULLISH_IFVG [2608.36-2648.56] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2619.19-2626.02] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2577.79; Pure PA: Support-to-Resistance polarity flip @ 2648.56; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [85767.15-85789.36] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [85932.41-86153.09] (IDM_SWEPT_CONFIRMED); MACRO_INVALIDATED: BEARISH entry zone [86017.64-86067.86] reaches/exceeds H4 invalidation 85424.42
- **JD25**: H1_M15_UNALIGNED: M15 MSS: Bullish body close shift above 116359.93; POI: H1 BULLISH_IFVG [116173.88-116245.79] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [116491.94-117888.71] (CLEAR_DIRECT_POI); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [59156.31-60806.02] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [62828.06-64056.81] (NO_IDM_NEEDED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 63416.52; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 43205.75 (2-candle hold); POI: H4 BULLISH_BREAKER [41856.20-43192.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43237.30; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_100**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [305.57-305.94] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [306.47-306.74] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 307.39; Pure PA: Support-to-Resistance polarity flip @ 305.94
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 15873.93; awaiting 2-candle hold; M15 MSS: Bullish body close shift above 15870.23; POI: H1 BULLISH_IFVG [15854.52-15868.13] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [15916.44-15918.34] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 15873.93; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 5460.45; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_BREAKER [5414.82-5453.91] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [5465.74-5497.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5434.85; Pure PA: Support-to-Resistance polarity flip @ 5446.94; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

