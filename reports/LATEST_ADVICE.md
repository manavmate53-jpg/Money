# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-28 17:33:26 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 37/30)`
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
- JD75: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2771.54; POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2819.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: MACRO_INVALIDATED: POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [44.99-45.87] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 42.64; Pure PA: Support-to-Resistance polarity flip @ 43.93; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [42.09-42.32] reaches/falls below H4 invalidation 43.93
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1006669.55 (3-candle hold); POI: H4 BULLISH_FVG [1003261.07-1003894.35] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1002159.65; Pure PA: Support-to-Resistance polarity flip @ 1003454.01; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- 1HZ50V: H1_M15_UNALIGNED: Liquidity: P4HL swept at 255681.14 (4-candle hold); POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [258070.64-259833.25] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 256971.67; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; M15 MSS: Bearish body close shift below 2771.54; POI: H4 BEARISH_BREAKER [2791.62-2874.87] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2819.43; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: MACRO_INVALIDATED: POI: H4 BULLISH_OB [40.91-42.64] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [44.99-45.87] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 42.64; Pure PA: Support-to-Resistance polarity flip @ 43.93; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [42.09-42.32] reaches/falls below H4 invalidation 43.93
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 1006669.55 (3-candle hold); POI: H4 BULLISH_FVG [1003261.07-1003894.35] (NO_IDM_NEEDED); POI: H4 BEARISH_OB [1008674.69-1020579.84] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 1002159.65; Pure PA: Support-to-Resistance polarity flip @ 1003454.01; Candlestick Trigger: BEARISH_ENGULFING; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **1HZ50V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 255681.14 (4-candle hold); POI: H4 BULLISH_BREAKER [252828.96-256049.15] (IDM_SWEPT_CONFIRMED); POI: H1 BEARISH_OB [258070.64-259833.25] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 256971.67; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ10V**: H1_M15_UNALIGNED: POI: H4 BEARISH_OB [9896.49-9917.36] (IDM_SWEPT_CONFIRMED); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Pure PA: Support-to-Resistance polarity flip @ 9855.13; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ75V**: H1_M15_UNALIGNED: POI: H4 BEARISH_BREAKER [2705.14-2795.90] (NO_IDM_NEEDED)
- **1HZ100V**: H1_M15_UNALIGNED: Liquidity: EQH swept at 2632.72 (3-candle hold); POI: H4 BULLISH_BREAKER [2487.84-2573.94] (NO_IDM_NEEDED); POI: M15 BEARISH_FVG [2595.60-2612.28] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2540.06; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **JD10**: H1_M15_UNALIGNED: Liquidity: P4HH swept at 85302.39 (3-candle hold); POI: H4 BULLISH_IFVG [84869.55-85105.18] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [85213.04-85328.41] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 85116.10; k-NN Analog Gate on JD10: blocked setup (k=20 win_rate=50.0% < 55% or avg_r=-0.17R <= +0.15R)
- **JD25**: MACRO_INVALIDATED: Liquidity Watch: H1_SSL wicked at 121569.15; awaiting 2-candle hold; Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_IFVG [120928.87-120940.63] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [123503.17-123702.73] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 121622.03; MACRO_INVALIDATED: BEARISH SL 122268.86 sits beyond H4 invalidation 122009.06
- **JD50**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_OB [59156.31-60806.02] (CLEAR_DIRECT_POI); POI: H1 BEARISH_OB [61865.42-62670.20] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 62307.28; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_75**: H1_M15_UNALIGNED: POI: H4 BULLISH_OB [42279.73-43759.91] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 43922.68
- **R_100**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 332.61 (4-candle hold); POI: M15 BULLISH_BREAKER [332.91-337.53] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [340.33-341.90] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 336.73; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **BOOM1000**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [16186.27-16250.31] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [16298.18-16315.54] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 16233.73
- **CRASH1000**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H1 BULLISH_OB [5463.73-5496.46] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [5489.21-5493.68] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 5478.20; Pure PA: Support-to-Resistance polarity flip @ 5493.68; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

