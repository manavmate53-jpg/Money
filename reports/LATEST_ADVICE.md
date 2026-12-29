# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-29 09:13:35 UTC***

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
- JD75: MACRO_INVALIDATED: Liquidity: EQL swept at 2792.38 (3-candle hold); Liquidity Watch: BSL wicked at 2820.57; awaiting 3-candle hold; POI: H1 BULLISH_FVG [2773.23-2807.77] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2789.63; Pure PA: Support-to-Resistance polarity flip @ 2819.43; MACRO_INVALIDATED: BULLISH entry zone [2797.30-2808.27] reaches/falls below H4 invalidation 2848.55
- JD100: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 43.98; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [44.99-45.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42.78; Pure PA: Support-to-Resistance polarity flip @ 43.93; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- 1HZ25V: MACRO_INVALIDATED: Liquidity: P4HL swept at 998183.43 (2-candle hold); POI: H1 BULLISH_IFVG [997371.88-999115.26] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [999415.27-1001489.99] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 999657.52; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH SL 995534.65 sits beyond H4 invalidation 997371.88
- 1HZ50V: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [269685.82-270813.15] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BEARISH entry zone [270040.00-270458.97] reaches/exceeds H4 invalidation 258274.52

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: MACRO_INVALIDATED: Liquidity: EQL swept at 2792.38 (3-candle hold); Liquidity Watch: BSL wicked at 2820.57; awaiting 3-candle hold; POI: H1 BULLISH_FVG [2773.23-2807.77] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Resistance-to-Support polarity flip @ 2789.63; Pure PA: Support-to-Resistance polarity flip @ 2819.43; MACRO_INVALIDATED: BULLISH entry zone [2797.30-2808.27] reaches/falls below H4 invalidation 2848.55
- **JD100**: H1_M15_UNALIGNED: Liquidity Watch: P4HH wicked at 43.98; awaiting 3-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [44.99-45.87] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 42.78; Pure PA: Support-to-Resistance polarity flip @ 43.93; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ25V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 998183.43 (2-candle hold); POI: H1 BULLISH_IFVG [997371.88-999115.26] (IDM_SWEPT_CONFIRMED); POI: M15 BEARISH_OB [999415.27-1001489.99] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 999657.52; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH SL 995534.65 sits beyond H4 invalidation 997371.88
- **1HZ50V**: MACRO_INVALIDATED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_BREAKER [259880.73-268481.40] (NO_IDM_NEEDED); POI: M15 BEARISH_OB [269685.82-270813.15] (CLEAR_DIRECT_POI); MACRO_INVALIDATED: BEARISH entry zone [270040.00-270458.97] reaches/exceeds H4 invalidation 258274.52
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9834.47 (3-candle hold); POI: M15 BULLISH_OB [9827.60-9834.31] (CLEAR_DIRECT_POI); Inducement Warning: Unswept IDM at 9983.61 resting in front of Bearish POI; Pure PA: Support-to-Resistance polarity flip @ 9838.34; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 2705.14; awaiting 3-candle hold; POI: H4 BULLISH_IFVG [2650.50-2681.27] (NO_IDM_NEEDED); POI: H4 BEARISH_BREAKER [2705.14-2795.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2694.59; Pure PA: Support-to-Resistance polarity flip @ 2741.94; Candlestick Trigger: BULLISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 2648.58 (4-candle hold); POI: H4 BULLISH_BREAKER [2487.84-2573.94] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2633.93; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_OB [84539.00-84821.06] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [85514.17-85747.44] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 85310.34; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 119211.80 (3-candle hold); POI: H1 BULLISH_IFVG [118638.65-118994.28] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [119651.48-120444.40] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 118947.42; Candlestick Trigger: BULLISH_PIN_BAR; k-NN Analog Gate on JD25: blocked setup (k=20 win_rate=25.0% < 55% or avg_r=-0.12R <= +0.15R)
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 60780.35 (3-candle hold); POI: H4 BULLISH_OB [59156.31-60806.02] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_FVG [61217.69-61395.88] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 60663.52; Pure PA: Support-to-Resistance polarity flip @ 61089.20; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Liquidity Watch: PDH wicked at 43922.68; awaiting 2-candle hold; Structure: Bullish HH/HL structure progression; M15 MSS: Bearish body close shift below 44126.36; POI: H4 BULLISH_OB [42279.73-43759.91] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [44191.27-44813.62] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 43416.54; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: BSL swept at 343.02 (2-candle hold); POI: H1 BULLISH_BREAKER [335.29-343.97] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [340.33-341.90] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 340.12; Pure PA: Support-to-Resistance polarity flip @ 341.96; k-NN Analog Gate on R_100: blocked setup (k=20 win_rate=45.0% < 55% or avg_r=+0.57R <= +0.15R)
- **BOOM1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [15997.33-16062.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [16201.21-16298.18] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 16077.51; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_FVG [5436.48-5439.96] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [5465.74-5497.88] (CLEAR_DIRECT_POI); Price Action: Strict Bullish One-Time Framing (HH+HL+HC); Pure PA: Support-to-Resistance polarity flip @ 5463.73; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

