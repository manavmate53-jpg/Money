# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-29 03:53:25 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 38/30)`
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
- JD75: H1_M15_UNALIGNED: Liquidity: EQL swept at 2754.38 (4-candle hold); POI: M15 BULLISH_IFVG [2750.78-2779.54] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2750.72; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- JD100: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 42.24; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [44.99-45.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42.64; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: EQH swept at 1007855.76 (3-candle hold); POI: H1 BULLISH_OB [997734.36-1003452.39] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1002800.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [262028.63-262091.77] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [259880.73-268481.40] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Liquidity: EQL swept at 2754.38 (4-candle hold); POI: M15 BULLISH_IFVG [2750.78-2779.54] (CLEAR_DIRECT_POI); POI: H4 BEARISH_BREAKER [2746.65-2843.03] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2750.72; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: H1_SSL wicked at 42.24; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [44.99-45.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42.64; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 1007855.76 (3-candle hold); POI: H1 BULLISH_OB [997734.36-1003452.39] (CLEAR_DIRECT_POI); POI: H4 BEARISH_OB [1008674.69-1020579.84] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 1002800.92; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [262028.63-262091.77] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [259880.73-268481.40] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 9864.18 (2-candle hold); POI: H1 BULLISH_IFVG [9852.17-9860.27] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [9896.49-9917.36] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 9853.92; Pure PA: Support-to-Resistance polarity flip @ 9869.34; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: M15 BULLISH_IFVG [2635.70-2642.62] (NO_IDM_NEEDED); POI: H4 BEARISH_FVG [2650.50-2681.27] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 2681.27; Candlestick Trigger: BULLISH_ENGULFING; k-NN Analog Gate on 1HZ75V: blocked setup (k=20 win_rate=55.0% < 55% or avg_r=+0.00R <= +0.15R)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2633.20 (3-candle hold); POI: H4 BULLISH_BREAKER [2487.84-2573.94] (CLEAR_DIRECT_POI); POI: M15 BEARISH_IFVG [2614.41-2616.70] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2573.94; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [84539.00-84821.06] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [85213.04-85328.41] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 85090.72; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 118947.42 (4-candle hold); POI: H4 BULLISH_OB [118580.49-119651.48] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [119651.48-120444.40] (NO_IDM_NEEDED); Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **JD50**: H1_M15_UNALIGNED: M15 MSS: Bearish body close shift below 61260.41; POI: H4 BULLISH_IFVG [60806.02-61183.20] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [61891.91-62405.47] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 60663.52; Pure PA: Support-to-Resistance polarity flip @ 61183.20; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [42279.73-43759.91] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [44517.53-44819.53] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43922.68; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: PDL swept at 336.73 (3-candle hold); POI: H1 BULLISH_OB [326.31-333.81] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [340.33-341.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 339.14; Pure PA: Support-to-Resistance polarity flip @ 336.73; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [16181.22-16187.24] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 16125.73; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 5407.16 (5-candle hold); POI: H4 BEARISH_OB [5465.74-5497.88] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 5425.85; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

