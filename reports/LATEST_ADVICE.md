# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-30 20:18:18 UTC***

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
- JD75: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2942.91; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 2920.52; POI: H4 BULLISH_FVG [2872.84-2919.19] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [2933.31-2939.81] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2865.02; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- JD100: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [52.32-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [53.45-54.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 51.77
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: BSL swept at 982541.70 (4-candle hold); POI: M15 BULLISH_OB [978832.12-981398.51] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [985176.42-988933.15] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 980028.58; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.10R <= +0.15R)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [272513.13-272584.87] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 272513.13; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity Watch: EQH wicked at 2942.91; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 2920.52; POI: H4 BULLISH_FVG [2872.84-2919.19] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [2933.31-2939.81] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2865.02; k-NN Analog Gate on JD75: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **JD100**: H1_M15_UNALIGNED: POI: H4 BULLISH_FVG [52.32-54.45] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [53.45-54.45] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 51.77
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: BSL swept at 982541.70 (4-candle hold); POI: M15 BULLISH_OB [978832.12-981398.51] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [985176.42-988933.15] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 980028.58; Candlestick Trigger: BEARISH_PIN_BAR; k-NN Analog Gate on 1HZ25V: blocked setup (k=20 win_rate=30.0% < 55% or avg_r=+0.10R <= +0.15R)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_FVG [272513.13-272584.87] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 272513.13; Candlestick Trigger: INSIDE_BAR_BULLISH_BREAKOUT; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 9772.83 (5-candle hold); POI: M15 BULLISH_BREAKER [9786.89-9795.62] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [9816.83-9848.11] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9808.76; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [2650.50-2681.27] (CLEAR_DIRECT_POI); POI: H1 BEARISH_BREAKER [2703.27-2748.15] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 2689.98; Pure PA: Support-to-Resistance polarity flip @ 2695.19
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 2481.28; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [2487.84-2573.94] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_FVG [2501.13-2514.02] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2514.02; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on 1HZ100V: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=+0.41R <= +0.15R)
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 85714.88; awaiting 3-candle hold; POI: H4 BULLISH_FVG [85601.08-85632.17] (NO_IDM_NEEDED); POI: H1 BEARISH_OB [85719.07-85865.41] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 85601.08; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 116185.11 (2-candle hold); POI: H4 BEARISH_OB [118607.73-119918.59] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [62828.06-64056.81] (CLEAR_DIRECT_POI); k-NN Analog Gate on JD50: blocked setup (k=20 win_rate=35.0% < 55% or avg_r=+0.23R <= +0.15R)
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 42749.81; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [41856.20-43192.61] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [43416.54-43818.55] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 42710.01; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity Watch: P4HL wicked at 305.94; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BEARISH_FVG [307.34-309.18] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 309.18; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [16064.28-16105.63] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [16153.48-16158.86] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 16078.63; Pure PA: Support-to-Resistance polarity flip @ 16129.01; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: EQL swept at 5463.05 (3-candle hold); POI: H4 BULLISH_IFVG [5455.86-5465.74] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5465.74-5497.88] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 5467.27; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

