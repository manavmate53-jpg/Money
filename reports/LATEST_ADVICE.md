# 🏛 CAPITAL ADVISOR — $100 LIVE EXECUTION BLUEPRINT
*Auto-updated every 5m by the Execution & Risk Desk (`hourly_execution_desk.yml`)*  
*Last Refresh: **2026-12-26 08:47:56 UTC***

---

## 📊 1. 30-DAY CALIBRATION & VAULT SCOREBOARD
- **Readiness State**: `TRAINING_CALIBRATION (Day 35/30)`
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
- JD75: H1_M15_UNALIGNED: POI: H1 BULLISH_BREAKER [2775.36-2849.99] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2830.20; Pure PA: Support-to-Resistance polarity flip @ 2824.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- JD100: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 39.94 (5-candle hold); POI: H4 BULLISH_OB [35.93-37.36] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 38.83; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- 1HZ25V: H1_M15_UNALIGNED: Liquidity: PDL swept at 1012902.42 (4-candle hold); POI: M15 BULLISH_IFVG [1014858.19-1016863.46] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1020895.08; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- 1HZ50V: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [253483.89-259732.96] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 259141.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required

---

## ⚠️ 5. GEMINI COUNCIL WARNING / EDGE NOTE
> *[CRASH1000] Require a minimum of 3 consecutive M15 closing candles above the structural break level before validating limit pullback entries on synthetic volatility indices.*


### Why Other Indices Were Disqualified on $100 Capital
- **STEPINDEX**: H1_M15_UNALIGNED: VOLATILITY_SHOCK_PAUSE (2 H1 bars): Single-candle range spike 4.78x > 3.0x ATR_14
- **JD75**: H1_M15_UNALIGNED: POI: H1 BULLISH_BREAKER [2775.36-2849.99] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [2813.73-2859.97] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 2830.20; Pure PA: Support-to-Resistance polarity flip @ 2824.56; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 39.94 (5-candle hold); POI: H4 BULLISH_OB [35.93-37.36] (CLEAR_DIRECT_POI); Pure PA: Resistance-to-Support polarity flip @ 38.83; Candlestick Trigger: BEARISH_PIN_BAR; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **1HZ25V**: H1_M15_UNALIGNED: Liquidity: PDL swept at 1012902.42 (4-candle hold); POI: M15 BULLISH_IFVG [1014858.19-1016863.46] (NO_IDM_NEEDED); POI: H4 BEARISH_IFVG [1018412.14-1020750.89] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 1020895.08; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ50V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H4 BULLISH_IFVG [253483.89-259732.96] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 259141.97; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ10V**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 9900.52 (2-candle hold); POI: H4 BULLISH_OB [9865.83-9885.24] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_BREAKER [9948.88-9970.26] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 9912.38; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **1HZ75V**: H1_M15_UNALIGNED: Structure: Bullish HH/HL structure progression; POI: H1 BULLISH_IFVG [2709.00-2721.87] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [2746.54-2772.66] (CLEAR_DIRECT_POI); Pure PA: Support-to-Resistance polarity flip @ 2742.65; Candlestick Trigger: BEARISH_PIN_BAR; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **1HZ100V**: MACRO_INVALIDATED: Liquidity: P4HL swept at 2524.64 (3-candle hold); POI: H4 BULLISH_IFVG [2449.92-2459.47] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [2546.36-2549.99] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 2504.32; Pure PA: Support-to-Resistance polarity flip @ 2552.20; Candlestick Trigger: BULLISH_PIN_BAR; MACRO_INVALIDATED: BULLISH entry zone [2453.94-2460.23] reaches/falls below H4 invalidation 2477.73
- **JD10**: H1_M15_UNALIGNED: Liquidity Watch: PDL wicked at 84955.15; awaiting 3-candle hold; Structure: Bullish HH/HL structure progression; POI: M15 BULLISH_IFVG [84894.74-84924.56] (CLEAR_DIRECT_POI); POI: H1 BEARISH_IFVG [85053.72-85069.24] (IDM_SWEPT_CONFIRMED); Pure PA: Support-to-Resistance polarity flip @ 84943.64; Candlestick Trigger: BULLISH_ENGULFING; Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **JD25**: H1_M15_UNALIGNED: POI: H4 BULLISH_IFVG [122705.46-123187.83] (NO_IDM_NEEDED); Pure PA: Resistance-to-Support polarity flip @ 122982.53
- **JD50**: H1_M15_UNALIGNED: Liquidity: P4HL swept at 59100.27 (3-candle hold); POI: H4 BULLISH_BREAKER [58408.15-59377.17] (CLEAR_DIRECT_POI); POI: H4 BEARISH_IFVG [59150.33-59831.54] (NO_IDM_NEEDED); Pure PA: Support-to-Resistance polarity flip @ 59831.54; Candlestick Trigger: BULLISH_PIN_BAR; Macro Gate: Rejected setup because H4 macro bias is NEUTRAL without MSS
- **R_75**: H1_M15_UNALIGNED: Structure: Bearish LL/LH structure progression; POI: H4 BULLISH_FVG [39790.82-40699.22] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_OB [41856.20-43192.61] (CLEAR_DIRECT_POI); Price Action: Strict Bearish One-Time Framing (LL+LH+LC); Regime Filter: ROTATIONAL_RANGE blocks trend continuation; sweep fade required
- **R_100**: H1_M15_UNALIGNED: Liquidity: H1_BSL swept at 359.21 (3-candle hold); POI: H4 BULLISH_IFVG [345.00-345.62] (CLEAR_DIRECT_POI); POI: H4 BEARISH_FVG [356.42-360.64] (IDM_SWEPT_CONFIRMED); Pure PA: Resistance-to-Support polarity flip @ 348.94; Macro Gate: Rejected counter-macro BEARISH setup (H4 bias is BULLISH)
- **BOOM1000**: H1_M15_UNALIGNED: Liquidity: H1_SSL swept at 16030.75 (4-candle hold); POI: H4 BULLISH_OB [15948.11-16032.05] (IDM_SWEPT_CONFIRMED); POI: H4 BEARISH_IFVG [16107.85-16142.78] (NO_IDM_NEEDED); Candlestick Trigger: BULLISH_ENGULFING; Macro Gate: Rejected counter-macro BULLISH setup (H4 bias is BEARISH)
- **CRASH1000**: RISK_CAP_EXCEEDED: DISQUALIFIED_ON_$100: Minimum lot 0.2 on CRASH1000 with 12.50 pt SL risks $2.50 (2.5%), exceeding $2.00 hard cap.

