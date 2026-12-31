# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-31 22:38:06 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 41/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: P4HH swept at 3005.29 (4-candle hold); POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [2988.50-2991.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2973.31; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- JD100: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [49.05-50.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [52.32-54.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 52.59; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 989203.16 (2-candle hold); POI: H4 BULLISH_FVG [981252.27-987498.27] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [990408.81-991946.65] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 986694.96; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: MACRO_INVALIDATED: Liquidity: P4HL swept at 275237.45 (2-candle hold); M15 MSS: Bearish body close shift below 275810.23; POI: H1 BULLISH_OB [273548.33-275603.53] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [277088.89-280259.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 274866.49; Pure PA: Support-to-Resistance polarity flip @ 278448.84; MACRO_INVALIDATED: BULLISH SL 273353.93 sits beyond H4 invalidation 273355.39

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 3005.29 (4-candle hold); POI: H4 BULLISH_FVG [2877.58-2919.04] (CLEAR_DIRECT_POI); POI: M15 BEARISH_FVG [2988.50-2991.37] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2973.31; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD100**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [49.05-50.61] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [52.32-54.45] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 52.59; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 989203.16 (2-candle hold); POI: H4 BULLISH_FVG [981252.27-987498.27] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [990408.81-991946.65] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 986694.96; Candlestick Trigger: INSIDE_BAR_BEARISH_BREAKOUT; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 275237.45 (2-candle hold); M15 MSS: Bearish body close shift below 275810.23; POI: H1 BULLISH_OB [273548.33-275603.53] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [277088.89-280259.72] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 274866.49; Pure PA: Support-to-Resistance polarity flip @ 278448.84; MACRO_INVALIDATED: BULLISH SL 273353.93 sits beyond H4 invalidation 273355.39
- **1HZ10V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_IFVG [9761.61-9762.29] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [9816.83-9848.11] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 9766.19; Pure PA: Support-to-Resistance polarity flip @ 9770.29; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [2645.07-2664.94] (NO_IDM_NEEDED); POI: H1 BEARISH_BREAKER [2703.27-2748.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2656.88; Pure PA: Support-to-Resistance polarity flip @ 2662.18; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2632.72; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [2608.36-2648.56] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [2653.64-2681.60] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2635.79; Pure PA: Support-to-Resistance polarity flip @ 2648.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD10**: MACRO_INVALIDATED: Liquidity: P4HL swept at 85919.18 (4-candle hold); POI: H4 BULLISH_IFVG [85767.15-85789.36] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [85929.17-86149.54] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85718.15; Candlestick Trigger: BEARISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [85766.38-85801.23] reaches/falls below H4 invalidation 85848.19
- **JD25**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [116394.27-116582.12] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [118607.73-119918.59] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 117158.85; Pure PA: Support-to-Resistance polarity flip @ 117888.71; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD50**: H1_M15_UNALIGNED: Inducement Warning: Unswept IDM at 58318.56 resting in front of Bullish POI; POI: H1 BEARISH_IFVG [63767.49-63957.22] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 64001.73; Pure PA: Support-to-Resistance polarity flip @ 63826.74
- **R_75**: H1_M15_UNALIGNED: POI: H4 BEARISH_OB [43115.68-43877.24] (NO_IDM_NEEDED)
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 303.31; awaiting 2-candle hold; Liquidity: BSL swept at 305.57 (2-candle hold); POI: H1 BULLISH_OB [301.78-306.92] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [305.65-307.61] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 305.57; Pure PA: Support-to-Resistance polarity flip @ 305.94; Entry Mode: MARKET_CONFIRMATION (sweep + M15 MSS, dist=0.31, H4 conf=0.72); k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [15939.31-16045.13] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16153.48-16158.86] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 16078.63; Pure PA: Support-to-Resistance polarity flip @ 16129.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [5455.86-5465.74] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5465.74-5497.88] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 5483.31; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

